"""Paths and settings.

Settings live in DATA_DIR/settings.json. Secrets (OAuth tokens) live in DATA_DIR/tokens/ with 0600 permissions.
Everything the dashboard can change goes through load_settings()/save_settings().
"""
from __future__ import annotations

import copy
import json
import os
import secrets
import threading
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
ROOT_DIR = APP_DIR.parent
# Desktop edition (Benefit Math Studio): everything lives in the user's home folder, no server, no Drive.
DESKTOP = os.environ.get("MACHINE_DESKTOP") == "1"
HOME_DIR = Path(os.environ.get("BM_HOME", Path.home() / "BenefitMath")).resolve()
DATA_DIR = Path(os.environ.get("MACHINE_DATA", (HOME_DIR / "data") if DESKTOP else (ROOT_DIR / "data"))).resolve()
INBOX_DIR = HOME_DIR / "videos-to-make"     # desktop: drop a package .json here and it is picked up
FACES_DIR = HOME_DIR / "faces"              # desktop: optional photos for thumbnails (faces/<mood>/*.jpg)
CONTENT_DIR = Path(__file__).resolve().parent / "content"
FONTS_DIR = ROOT_DIR / "assets" / "fonts"
DEFAULTS_DIR = APP_DIR / "defaults"

SETTINGS_FILE = DATA_DIR / "settings.json"
TOKENS_DIR = DATA_DIR / "tokens"
WORK_DIR = DATA_DIR / "work"          # renders in progress / finished videos
DB_FILE = DATA_DIR / "machine.db"
LOCAL_DRIVE_DIR = DATA_DIR / "local_drive"   # used when MACHINE_OFFLINE=1 (tests / demo)

OFFLINE = os.environ.get("MACHINE_OFFLINE") == "1"

_lock = threading.RLock()

DEFAULT_SLOTS = {"short1": "07:00", "longA": "09:00", "longB": "12:00", "longC": "15:00", "short2": "18:00"}


def ensure_dirs() -> None:
    dirs = [DATA_DIR, TOKENS_DIR, WORK_DIR]
    if DESKTOP:
        dirs += [INBOX_DIR, FACES_DIR] + [FACES_DIR / m for m in ("thinking", "worried", "happy")]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(TOKENS_DIR, 0o700)
    except OSError:
        pass


def _default_channels() -> dict:
    with open(DEFAULTS_DIR / ("channels_desktop.json" if DESKTOP else "channels.json"), encoding="utf-8") as f:
        return json.load(f)


def default_settings() -> dict:
    return {
        "version": 1,
        "password_hash": "",
        "secret_key": secrets.token_hex(32),
        "google": {"client_id": "", "client_secret": "", "tts_api_key": ""},
        "telegram": {"bot_token": "", "chat_id": ""},
        "emergency_stop": False,
        "youtube_audited": False,   # until Google approves the API audit, uploads stay private
        "drive": {"connected": False, "email": "", "root_id": "", "folders": {}},
        "channels": _default_channels(),
    }


def _merge_defaults(cur: dict, dflt: dict) -> dict:
    """Add keys that exist in defaults but are missing in the saved settings (after an update)."""
    for k, v in dflt.items():
        if k not in cur:
            cur[k] = copy.deepcopy(v)
        elif isinstance(v, dict) and isinstance(cur[k], dict) and k != "channels":
            _merge_defaults(cur[k], v)
    if "channels" in dflt:
        for cid, ch in dflt["channels"].items():
            if cid in cur["channels"]:
                _merge_defaults(cur["channels"][cid], ch)
                _merge_sources(cur["channels"][cid], ch)
    return cur


# Source URLs that moved; saved settings are fixed on load.
MOVED_URLS = {
    "https://www.bls.gov/feed/news_release.rss": "https://www.bls.gov/feed/cpi.rss",
    # bls_latest.rss is one "Latest Numbers" page, not news items -> use the CPI release feed instead
    "https://www.bls.gov/feed/bls_latest.rss": "https://www.bls.gov/feed/cpi.rss",
}
RENAMED_SOURCES = {"bls_news": "التضخم CPI · BLS"}


def _migrate(s: dict) -> dict:
    """One-time changes to saved settings (each runs once; recorded in _migrations once settings are saved)."""
    done = set(s.get("_migrations", []))
    if "trump_accounts_priority" not in done:
        m = s.get("channels", {}).get("money")
        if m is not None and "trump account" not in [w.lower() for w in m.get("priority_keywords", [])]:
            m.setdefault("priority_keywords", []).append("trump account")
        done.add("trump_accounts_priority")
    if "money_full_auto" not in done:                  # owner asked (2026-11-17): no manual review at all
        m = s.get("channels", {}).get("money")
        if m is not None:
            m["full_auto"] = True
            m["auto_publish"] = True
        done.add("money_full_auto")
    if "bm_light_calm" not in done:                    # owner asked (2027-01-02): white theme, big type, calm pace
        b = s.get("channels", {}).get("benefitmath")
        if b is not None:
            d = _default_channels().get("benefitmath", {})
            b.setdefault("theme", {}).update({k: d.get("theme", {}).get(k) for k in
                                              ("mode", "pace", "bg_top", "bg_bot", "accent", "accent2", "alert") if k in d.get("theme", {})})
            b.setdefault("voice", {})["rate"] = min(float(b.get("voice", {}).get("rate", 0.88)), 0.88)
            b["scene_pause"] = d.get("scene_pause", 0.8)
        done.add("bm_light_calm")
    s["_migrations"] = sorted(done)
    return s


def _merge_sources(cur_ch: dict, dflt_ch: dict) -> None:
    srcs = cur_ch.setdefault("sources", [])
    for src in srcs:
        if src.get("url") in MOVED_URLS:
            src["url"] = MOVED_URLS[src["url"]]
            if src.get("id") in RENAMED_SOURCES:
                src["name"] = RENAMED_SOURCES[src["id"]]
    have = {x.get("id") for x in srcs}
    for d in dflt_ch.get("sources", []):
        if d.get("id") not in have:          # new sources shipped in an update
            srcs.append(copy.deepcopy(d))


def load_settings() -> dict:
    with _lock:
        ensure_dirs()
        if not SETTINGS_FILE.exists():
            s = default_settings()
            save_settings(s)
            return s
        with open(SETTINGS_FILE, encoding="utf-8") as f:
            s = json.load(f)
        return _migrate(_merge_defaults(s, default_settings()))


def save_settings(s: dict) -> None:
    with _lock:
        ensure_dirs()
        tmp = SETTINGS_FILE.with_suffix(".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(s, f, ensure_ascii=False, indent=2)
        os.replace(tmp, SETTINGS_FILE)
        try:
            os.chmod(SETTINGS_FILE, 0o600)
        except OSError:
            pass


def update_settings(fn) -> dict:
    """Read-modify-write under the lock: update_settings(lambda s: s.update(...))."""
    with _lock:
        s = load_settings()
        fn(s)
        save_settings(s)
        return s


def channel(s: dict, cid: str) -> dict:
    return s["channels"][cid]


def token_path(name: str) -> Path:
    return TOKENS_DIR / f"{name}.json"


def load_token(name: str) -> dict | None:
    p = token_path(name)
    if not p.exists():
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save_token(name: str, data: dict) -> None:
    ensure_dirs()
    p = token_path(name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f)
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass


def delete_token(name: str) -> None:
    p = token_path(name)
    if p.exists():
        p.unlink()
