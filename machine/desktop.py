"""Benefit Math Studio: the desktop edition (one app on the user's own Ubuntu machine, no server, no Drive).

- Ready videos ship inside the app (machine/content/benefitmath/*.json). "Add the ready videos" copies them
  into the inbox folder with fresh publish dates (2 a day, starting tomorrow).
- Any package .json dropped into ~/BenefitMath/videos-to-make is imported by the worker.
- YouTube sign-in catches Google's redirect on 127.0.0.1:8765 by itself (no copy-paste).
"""
from __future__ import annotations

import json
import logging
import threading
import time
from datetime import date, datetime, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from . import config, db, events, pipeline
from .package import ET

log = logging.getLogger("machine.desktop")
CHANNEL = "benefitmath"
DAILY_SLOTS = ["longA", "longB"]


def bundled() -> list[Path]:
    d = config.CONTENT_DIR / CHANNEL
    return sorted(d.glob("*.json")) if d.exists() else []


def bundled_summary() -> list[dict]:
    out = []
    for p in bundled():
        try:
            pkg = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            continue
        out.append({"file": p.name, "id": pkg.get("id"), "title": pkg.get("youtube", {}).get("title", ""),
                    "series": pkg.get("series", ""), "in_db": bool(db.pkg_get(pkg.get("id", "")))})
    return out


def schedule(n: int, start: date | None = None, per_day: int = 2) -> list[tuple[str, str]]:
    """(date, slot) for n videos: per_day a day from `start` (default: tomorrow, US Eastern)."""
    if isinstance(start, str):
        start = date.fromisoformat(start) if start.strip() else None
    start = start or (datetime.now(ET).date() + timedelta(days=1))
    slots = DAILY_SLOTS[:max(1, min(per_day, len(DAILY_SLOTS)))]
    return [((start + timedelta(days=i // len(slots))).isoformat(), slots[i % len(slots)]) for i in range(n)]


def add_bundled(start: date | None = None, per_day: int = 2) -> int:
    """Copy the ready videos into the inbox with new dates. Already-added ones are skipped."""
    config.ensure_dirs()
    todo = []
    for p in bundled():
        pkg = json.loads(p.read_text(encoding="utf-8"))
        if db.pkg_get(pkg["id"]) or (config.INBOX_DIR / p.name).exists():
            continue
        todo.append((p, pkg))
    for (p, pkg), (d, slot) in zip(todo, schedule(len(todo), start, per_day)):
        pkg["date"], pkg["slot"], pkg["channel"] = d, slot, CHANNEL
        (config.INBOX_DIR / p.name).write_text(json.dumps(pkg, ensure_ascii=False, indent=1), encoding="utf-8")
    if todo:
        events.info(f"اتضاف {len(todo)} فيديو جاهز للطابور، بيبدأ نشرهم من {schedule(1, start)[0][0]}")
    return len(todo)


def import_inbox() -> int:
    """Import every new .json in the inbox; broken ones move to inbox/problems with a note."""
    config.ensure_dirs()
    n = 0
    for p in sorted(config.INBOX_DIR.glob("*.json")):
        try:
            pipeline.import_local(str(p))
            done = config.INBOX_DIR / "imported"
            done.mkdir(exist_ok=True)
            p.replace(done / p.name)
            n += 1
        except ValueError as e:
            if "موجودة قبل كده" in str(e):
                (config.INBOX_DIR / "imported").mkdir(exist_ok=True)
                p.replace(config.INBOX_DIR / "imported" / p.name)
                continue
            bad = config.INBOX_DIR / "problems"
            bad.mkdir(exist_ok=True)
            p.replace(bad / p.name)
            (bad / (p.stem + ".txt")).write_text(str(e), encoding="utf-8")
            events.warn(f"ملف {p.name} فيه مشكلة واتنقل لفولدر problems: {e}")
    return n


# ------------------------------------------------------------------ YouTube sign-in without copy-paste
_catcher: HTTPServer | None = None


def catch_oauth_redirect(on_done) -> bool:
    """Listen once on 127.0.0.1:8765 for Google's redirect, then call on_done(full_url). True if listening."""
    global _catcher
    if _catcher is not None:
        return True

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            full = "http://127.0.0.1:8765" + self.path
            ok, msg = True, "تم ربط القناة ✅ ارجع لبرنامج Benefit Math Studio."
            try:
                on_done(full)
            except Exception as e:                      # shown to the user in this tab
                ok, msg = False, f"الربط ماكملش: {e}"
            body = (f"<!doctype html><meta charset=utf-8><body style='font-family:sans-serif;direction:rtl;"
                    f"padding:40px;font-size:22px;background:#0E2A47;color:#F6F3EC'>{msg}</body>").encode()
            self.send_response(200 if ok else 400)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)
            threading.Thread(target=_stop_catcher, daemon=True).start()

        def log_message(self, *a):
            pass

    try:
        _catcher = HTTPServer(("127.0.0.1", 8765), H)
    except OSError as e:
        log.warning("oauth catcher: %s", e)
        return False
    threading.Thread(target=_catcher.serve_forever, daemon=True, name="oauth-catcher").start()
    threading.Timer(600, _stop_catcher).start()        # give up after 10 minutes
    return True


def _stop_catcher() -> None:
    global _catcher
    c, _catcher = _catcher, None
    if c is not None:
        time.sleep(0.5)
        c.shutdown()
        c.server_close()


# ------------------------------------------------------------------ launcher
def run(open_browser: bool = True) -> None:
    """One process: worker threads + dashboard on http://127.0.0.1:8090."""
    import os
    import webbrowser
    from . import worker
    from .web.app import main as web_main
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    config.ensure_dirs()
    os.environ.setdefault("DASH_HOST", "127.0.0.1")
    os.environ.setdefault("DASH_PORT", "8090")
    threading.Thread(target=worker.main, daemon=True, name="worker").start()
    if open_browser:
        url = f"http://127.0.0.1:{os.environ['DASH_PORT']}/"
        threading.Timer(1.5, lambda: webbrowser.open(url)).start()
    web_main()
