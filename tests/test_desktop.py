"""Desktop (Ubuntu) mode: bundled Benefit Math videos, inbox import, studio pages, BM thumbnails."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

from machine.factcheck import numbers_in
from machine.package import all_text, validate

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = sorted((ROOT / "machine" / "content" / "benefitmath").glob("*.json"))
DESK_CH = json.loads((ROOT / "machine" / "defaults" / "channels_desktop.json").read_text(encoding="utf-8"))


def _pkgs():
    return [json.loads(p.read_text(encoding="utf-8")) for p in BUNDLE]


def test_thirty_ready_videos():
    assert len(BUNDLE) == 30
    ids = [p["id"] for p in _pkgs()]
    assert len(set(ids)) == 30 and ids == sorted(ids)


@pytest.mark.parametrize("pkg", _pkgs(), ids=lambda p: p["id"][:5])
def test_bundled_package_is_valid(pkg):
    settings = {"channels": DESK_CH}
    assert validate(pkg, settings) == []
    assert pkg["thumbnail"]["template"] == "BM" and pkg["thumbnail"]["theme"] in "ABC"
    yt = pkg["youtube"]
    assert len(yt["title"]) <= 100 and len(yt["description"]) <= 5000
    assert sum(len(t) for t in yt["tags"]) <= 450
    assert "not affiliated" in yt["description"].lower()
    assert sum(1 for s in pkg["scenes"] if s.get("chapter")) >= 3


@pytest.mark.parametrize("pkg", _pkgs(), ids=lambda p: p["id"][:5])
def test_every_number_is_backed_by_a_fact(pkg):
    covered = set()
    for f in pkg["facts"]:
        covered |= numbers_in(f["value"])
    text = " ".join(s.get("vo", "") for s in pkg["scenes"]) + "\n" + all_text(pkg)
    missing = []
    for n in numbers_in(text):
        try:
            v = float(n)
        except ValueError:
            continue
        if (v > 10 or v != int(v)) and n not in covered:
            missing.append(n)
    assert missing == []


def test_bm_thumbnails_all_themes(tmp_path):
    from PIL import Image
    from machine.render import thumb_bm
    seen = set()
    for pkg in _pkgs():
        th = pkg["thumbnail"]["theme"]
        if th in seen:
            continue
        out = tmp_path / f"{th}.jpg"
        thumb_bm.render(pkg, str(out))
        im = Image.open(out)
        assert im.size == (1280, 720)
        seen.add(th)
    assert seen == {"A", "B", "C"}


DESKTOP_SCRIPT = r"""
import json, os, sys
sys.path.insert(0, os.getcwd())
from machine import config, desktop, db
config.ensure_dirs()
sch = desktop.schedule(5, "2027-01-04", 2)
assert sch[0] == ("2027-01-04", "longA") and sch[1] == ("2027-01-04", "longB") and sch[2][0] == "2027-01-05", sch
assert desktop.add_bundled("2027-01-04", 2) == 30
assert desktop.import_inbox() == 30
assert desktop.add_bundled("2027-01-04", 2) == 0
p = db.pkg_get("bm-30-social-security-scams-red-flags")
assert p["data"]["date"] == "2027-01-18", p["data"]["date"]
from machine.web.app import create_app
c = create_app().test_client()
assert c.get("/").status_code == 302
for u in ("/studio", "/videos", "/setup", "/settings", "/log"):
    r = c.get(u)
    assert r.status_code == 200, (u, r.status_code)
assert c.get("/studio/thumb/bm-02-cola-2027-what-it-means.jpg").status_code == 200
print("OK")
"""


def test_desktop_mode_end_to_end():
    home = tempfile.mkdtemp(prefix="bm-home-")
    env = dict(os.environ, MACHINE_DESKTOP="1", BM_HOME=home, MACHINE_OFFLINE="1")
    env.pop("MACHINE_DATA", None)
    r = subprocess.run([sys.executable, "-c", DESKTOP_SCRIPT], cwd=ROOT, env=env, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-2000:]
    assert "OK" in r.stdout
    assert (Path(home) / "faces" / "happy").is_dir()


@pytest.mark.parametrize("pkg", _pkgs(), ids=lambda p: p["id"][:5])
def test_long_videos_pass_eight_minutes(pkg):
    """Mid-roll ads need 8:00+. Estimated with the channel's voice rate, plus the pipeline's pause stretching."""
    from machine.pipeline import stretch_timeline
    from machine.render.video import estimate_speech
    ch = DESK_CH["benefitmath"]
    speech = [estimate_speech(s["vo"], ch["voice"]["rate"]) for s in pkg["scenes"]]
    assert stretch_timeline(speech, ch["min_long_seconds"])[-1].end >= 8 * 60 + 10
    assert build_ok(speech)


def build_ok(speech):
    from machine.render.video import build_timeline
    return build_timeline(speech)[-1].end >= 7 * 60  # real speech alone already near 8 minutes
