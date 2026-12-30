"""Builds the Benefit Math ready-made videos (machine/content/benefitmath/*.json).

Every video: hook -> promise -> rule -> worked example -> common mistake -> decision -> next video.
Every number on screen or in the voice is listed in `facts` with its official source
(literal = printed on that page, derived = computed from the rule on that page)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from machine.factcheck import numbers_in  # noqa: E402
from machine.package import all_text      # noqa: E402

OUT = REPO / "machine" / "content" / "benefitmath"

S = {   # official sources
    "cola27": ("SSA · 2027 COLA fact sheet", "https://www.ssa.gov/news/en/cola/factsheets/2027.html"),
    "pay27": ("SSA · 2027 payment schedule", "https://www.ssa.gov/pubs/EN-05-10031-2027.pdf"),
    "early": ("SSA · Benefits reduced at 62", "https://www.ssa.gov/benefits/retirement/planner/agereduction.html"),
    "delay": ("SSA · Delayed retirement credits", "https://www.ssa.gov/benefits/retirement/planner/delayret.html"),
    "fra": ("SSA · Full retirement age by birth year", "https://www.ssa.gov/benefits/retirement/planner/ageincrease.html"),
    "work": ("SSA · Receiving benefits while working", "https://www.ssa.gov/benefits/retirement/planner/whileworking.html"),
    "tax": ("SSA · Income taxes and your benefit", "https://www.ssa.gov/benefits/retirement/planner/taxes.html"),
    "p915": ("IRS · Publication 915", "https://www.irs.gov/publications/p915"),
    "w4v": ("IRS · Form W-4V", "https://www.irs.gov/forms-pubs/about-form-w-4-v"),
    "spouse": ("SSA · Benefits for spouses", "https://www.ssa.gov/benefits/retirement/planner/applying7.html"),
    "surv": ("SSA · Survivors benefits", "https://www.ssa.gov/benefits/survivors/"),
    "calc": ("SSA · How benefits are calculated", "https://www.ssa.gov/oact/cola/Benefits.html"),
    "acct": ("SSA · my Social Security", "https://www.ssa.gov/myaccount/"),
    "apply": ("SSA · Apply for retirement benefits", "https://www.ssa.gov/benefits/retirement/apply.html"),
    "dib": ("SSA · Disability benefits", "https://www.ssa.gov/benefits/disability/"),
    "ssi": ("SSA · Supplemental Security Income", "https://www.ssa.gov/ssi/"),
    "scam": ("SSA · Protect yourself from scams", "https://www.ssa.gov/scam/"),
    "partb27": ("Federal Register · 2027 Part B premium and deductible", "https://public-inspection.federalregister.gov/2026-23601.pdf"),
    "mc_signup": ("Medicare.gov · When to sign up", "https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-can-i-sign-up-for-medicare"),
    "mc_pen": ("Medicare.gov · Avoid late enrollment penalties", "https://www.medicare.gov/basics/costs/medicare-costs/avoid-penalties"),
    "mc_parts": ("Medicare.gov · Parts of Medicare", "https://www.medicare.gov/basics/get-started-with-medicare/medicare-basics/parts-of-medicare"),
    "mc_cover": ("Medicare.gov · What's not covered", "https://www.medicare.gov/providers-services/original-medicare/not-covered"),
    "mc_gap": ("Medicare.gov · Medigap basics", "https://www.medicare.gov/health-drug-plans/medigap"),
    "mc_ma": ("Medicare.gov · Medicare Advantage", "https://www.medicare.gov/health-drug-plans/health-plans/your-coverage-options"),
    "mc_work": ("Medicare.gov · Working past 65", "https://www.medicare.gov/basics/get-started-with-medicare/sign-up/when-does-medicare-coverage-start"),
}

DISCLAIMER = ("Educational content only, not financial, legal, tax or medical advice. Narration is AI-generated; "
              "every figure is checked against the official sources above. Benefit Math is independent and is not "
              "affiliated with the Social Security Administration, Medicare, the IRS or any government agency.")


def L(text, color="white", cue=None):
    d = {"text": text, "color": color}
    if cue:
        d["cue"] = cue
    return d


def C(label, value, color="accent", cue=None):
    d = {"label": label, "value": value, "color": color}
    if cue:
        d["cue"] = cue
    return d


def I(text, cue=None):
    d = {"text": text}
    if cue:
        d["cue"] = cue
    return d


def F(value, src, kind="derived", note=""):
    return {"value": value, "source": S[src][1], "kind": kind, "note": note}


VIDEOS: list[dict] = []


def video(n, slug, *, title, hook, bullets, tags, hashtags, thumb, scenes, facts, sources, ticker, series, nxt):
    desc = (hook.strip() + "\n\n"
            + "In this video:\n" + "\n".join(f"• {b}" for b in bullets) + "\n\n"
            + "Official sources:\n" + "\n".join(f"• {S[k][0]}: {S[k][1]}" for k in sources) + "\n\n"
            + (f"Watch next: {nxt}\n\n" if nxt else "")
            + " ".join(hashtags) + "\n\n" + DISCLAIMER)
    pkg = {
        "schema": 1, "id": f"bm-{n:02d}-{slug}", "channel": "benefitmath", "format": "long", "slot": "longA",
        "date": "2027-01-06", "priority": "normal", "series": series,
        "scenes": scenes, "facts": facts,
        "sources": [{"name": S[k][0], "url": S[k][1]} for k in sources],
        "ticker": ticker,
        "youtube": {"title": title, "description": desc, "tags": tags, "category_id": "27"},
        "thumbnail": dict(thumb, template="BM"),
    }
    VIDEOS.append(pkg)


def check(pkg) -> list[str]:
    covered = set()
    for f in pkg["facts"]:
        covered |= numbers_in(f["value"])
    spoken = " ".join(s.get("vo", "") for s in pkg["scenes"])
    bad = []
    for n in sorted(numbers_in(spoken + "\n" + all_text(pkg))):
        try:
            v = float(n)
        except ValueError:
            continue
        if v <= 10 and float(int(v)) == v:
            continue
        if n not in covered:
            bad.append(n)
    return bad


def main(mods):
    for mod in mods:
        __import__(mod)
    OUT.mkdir(parents=True, exist_ok=True)
    problems = 0
    words_total = 0
    for p in VIDEOS:
        bad = check(p)
        words = sum(len(s["vo"].split()) for s in p["scenes"])
        words_total += words
        flag = f"  UNCOVERED: {bad}" if bad else ""
        print(f"{p['id']:<52} {words:>5} words  ~{words / 150:.1f} min  {p['thumbnail']['theme']}{flag}")
        problems += bool(bad)
        (OUT / f"{p['id']}.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(VIDEOS)} videos, {words_total} words, problems: {problems}")


if __name__ == "__main__":
    raise SystemExit("run: python3 run.py")


def extend(n: int, scenes: list[dict], facts: list[dict] = ()) -> None:
    """Add scenes just before the outro of video n (and their facts)."""
    pkg = next(p for p in VIDEOS if p["id"].startswith(f"bm-{n:02d}-"))
    pkg["scenes"][-1:-1] = scenes
    pkg["facts"].extend(facts)


def Q(question, answer_lines, vo, chapter=None, color="accent"):
    """A viewer question scene (headline style)."""
    d = {"type": "headline", "pill": "YOU ASKED", "lines": [L(question)] if isinstance(question, str) else question,
         "sub": {"text": answer_lines, "color": color}, "vo": vo}
    if chapter:
        d["chapter"] = chapter
    return d


def K(chapter, label, cards, vo):
    """Cards scene from [(title, text), ...]; colors rotate."""
    cols = ["accent", "accent2", "alert", "accent"]
    return {"type": "cards", "chapter": chapter, "label": label,
            "cards": [C(t, x, cols[i % 4], None) for i, (t, x) in enumerate(cards)], "vo": vo}


def X(chapter, title, items, vo):
    """Checklist scene."""
    return {"type": "checklist", "chapter": chapter, "title": title, "items": [I(t, None) for t in items], "vo": vo}


def photo(n: int, name: str) -> None:
    pkg = next(p for p in VIDEOS if p["id"].startswith(f"bm-{n:02d}-"))
    pkg["thumbnail"]["photo"] = name
