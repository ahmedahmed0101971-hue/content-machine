import json
import time
from datetime import datetime, timedelta, timezone

from machine import config, nichex, niche

SUBS = ["eligibility", "enrollment", "costs", "dental", "advantage plans", "part d drugs", "for disabled", "en español"]


def fake_suggest(q, hl, gl):
    q = q.strip()
    out = []
    for s in SUBS:
        for extra in ["", " 2026", " explained", " for seniors", " how to", " mistakes"]:
            out.append(f"medicare {s}{extra}")
    # rotate so different queries rank differently
    k = sum(map(ord, q)) % len(out)
    return (out[k:] + out[:k])[:10]


def fake_search(query, sort, period, limit, lang=None):
    now = time.time()
    res = []
    for i in range(limit):
        small = i % 4 == 0
        res.append({"id": f"{abs(hash(query)) % 10000}-{i}", "title": f"{query} full guide" if i % 2 else "random vlog",
                    "channel": f"ch{i % 12}", "channel_id": f"UC{i % 12}", "views": 200_000 if small else 30_000,
                    "duration": 900, "short": i % 5 == 0, "thumbnail": "t", "query": query,
                    "timestamp": now - 86400 * (30 + i * 20)})
    return res


def fake_channels(ids):
    now = datetime.now(timezone.utc)
    return {cid: {"title": cid, "subs": 5_000 if int(cid[2:]) % 4 == 0 else 2_000_000, "total_views": 1_000_000,
                  "videos": 40, "handle": "@" + cid,
                  "created": (now - timedelta(days=200 if int(cid[2:]) % 4 == 0 else 3000)).isoformat()} for cid in ids}


def test_parse_suggest_formats():
    jsonp = 'window.google.ac.h(["medicare",[["medicare part b",0,[512]],["medicare advantage",0]],{"k":1}])'
    assert nichex.parse_suggest(jsonp) == ["medicare part b", "medicare advantage"]
    assert nichex.parse_suggest('["x",["a b","c"]]') == ["a b", "c"]
    assert nichex.parse_suggest("garbage") == [] and nichex.parse_suggest("") == []


def test_tags_and_money():
    t = nichex.tag_keyword("how to apply for medicare en español for seniors")
    assert "how_to" in t["intents"] and {"spanish", "seniors"} <= set(t["segments"])
    assert nichex.monetization("medicare part b")["tier"] == "high"
    assert nichex.monetization("funny prank")["tier"] == "low"


def test_clusters_exclude_seed_and_years():
    kw = {f"medicare {s}{e}": {"strength": 1.0} for s in ["dental", "eligibility", "costs"] for e in ["", " 2026", " tips", " rules"]}
    cl = nichex.cluster_keywords(kw, "medicare", 10)
    heads = {c["head"] for c in cl}
    assert {"dental", "eligibility", "cost"} <= heads and "medicare" not in heads and "2026" not in heads


def test_full_explore_job(clean_db, monkeypatch):
    monkeypatch.setattr(nichex, "fetch_suggest", fake_suggest)
    monkeypatch.setattr(nichex.time, "sleep", lambda s: None)
    monkeypatch.setattr(niche, "search", fake_search)
    monkeypatch.setattr(niche, "channels_info", fake_channels)
    jid = nichex.new_job("Medicare", "en-US", "fast")
    assert nichex.next_queued()["id"] == jid
    rep = nichex.run_job(nichex.get_job(jid))
    job = nichex.get_job(jid)
    assert job["status"] == "done", job
    assert 4 <= len(rep["sub_niches"]) <= 6
    c = rep["sub_niches"][0]
    assert c["outliers"] > 0 and c["new_winners"] > 0 and 0 <= c["scores"]["total"] <= 100
    n = rep["niche"]
    assert n["viable_sub_niches"] >= 0 and n["roadmap"]["pillars"] and "seniors" in n["segments"]
    assert rep["new_channels"] and rep["new_channels"][0]["age_days"] <= 548
    assert (nichex.reports_dir() / f"{jid}.xlsx").exists()
    pack = nichex.combine([rep, rep])
    assert pack["count"] == 2 and pack["ranking"][0]["rank"] == 1
    json.dumps(pack, default=str)

    from machine.web.app import create_app
    app = create_app()
    app.config["TESTING"] = True
    config.update_settings(lambda s: s.update({"password_hash": s.get("password_hash") or "x"}))
    with app.test_client() as cl:
        with cl.session_transaction() as s:
            s["ok"] = True
            s["csrf"] = "t"
        assert "مستكشف النيش" in cl.get("/explore").get_data(as_text=True)
        html = cl.get(f"/explore/{jid}").get_data(as_text=True)
        assert "خطة البداية" in html and "النيشات الفرعية" in html
        assert cl.get(f"/explore/{jid}/download/xlsx").status_code == 200
        r = cl.post("/explore/combined", data={"csrf": "t", "sel": [jid], "fmt": "json"})
        assert r.status_code == 200
        r = cl.post("/explore", data={"csrf": "t", "seeds": "a: medicare\nexamen de manejo", "market": "es-US", "depth": "deep"})
        assert r.status_code == 302 and len([j for j in nichex.list_jobs() if j["status"] == "queued"]) == 2


def test_suggest_down_fails_clearly(clean_db, monkeypatch):
    def boom(*a):
        raise RuntimeError("x")
    monkeypatch.setattr(nichex, "fetch_suggest", boom)
    monkeypatch.setattr(nichex.time, "sleep", lambda s: None)
    jid = nichex.new_job("medicare")
    try:
        nichex.run_job(nichex.get_job(jid))
    except RuntimeError:
        pass
    assert nichex.get_job(jid)["status"] == "failed" and "الاقتراحات" in nichex.get_job(jid)["error"]


def test_segments_ignore_seed_and_flags():
    t = nichex.tag_keyword("medicare part b", "medicare")
    assert "seniors" not in t["segments"]
    assert "seniors" in nichex.tag_keyword("medicare for seniors", "medicare")["segments"]
    assert "politics" in nichex.tag_keyword("medicare for all debate", "medicare")["flags"]
    assert "noise" in nichex.tag_keyword("medicare talking dog commercial", "medicare")["flags"]
    assert "languages" in nichex.tag_keyword("medicare explained in hindi", "medicare")["segments"]


def test_cluster_drops_noise_and_merges():
    kw = {}
    for s in ["spouse", "spousal"]:
        for e in ["benefits", "rules", "2026 guide", "explained now"]:
            kw[f"social security {s} {e}"] = {"strength": 1.0}
    for e in ["", " funny", " new", " dog"]:
        kw[f"social security commercial{e}"] = {"strength": 5.0}
    for e in ["hindi a", "hindi b", "hindi c"]:
        kw[f"social security {e}"] = {"strength": 5.0}
    cl = nichex.cluster_keywords(kw, "social security", 10)
    heads = [c["head"] for c in cl]
    assert "commercial" not in heads and "hindi" not in heads
    assert len([h for h in heads if h.startswith("spous")]) == 1


def test_wipe_stops_running_job(clean_db, monkeypatch):
    jid = nichex.new_job("medicare")
    job = nichex.get_job(jid)
    nichex._save(job, status="running")
    (nichex.reports_dir()).mkdir(parents=True, exist_ok=True)
    (nichex.reports_dir() / "x.json").write_text("{}")
    assert nichex.wipe_all() == 1
    assert nichex.list_jobs() == [] and not (nichex.reports_dir() / "x.json").exists()
    import pytest
    with pytest.raises(nichex.Wiped):
        nichex._save(job, progress="x")

    def wiper(q, hl, gl):
        nichex.wipe_all()
        return ["medicare a"]
    jid = nichex.new_job("medicare")
    monkeypatch.setattr(nichex, "fetch_suggest", wiper)
    monkeypatch.setattr(nichex.time, "sleep", lambda s: None)
    assert nichex.run_job(nichex.get_job(jid)) == {} and nichex.list_jobs() == []


def test_money_seed_wins_and_blocked_requeues(clean_db, monkeypatch):
    assert nichex.monetization("minecraft car tutorial app", "minecraft")["tier"] == "low"
    assert nichex.monetization("credit score card", "credit score")["tier"] == "high"
    assert nichex._stem("illinois") == "illinois"

    def blocked(*a, **k):
        raise RuntimeError("Unable to download API page: HTTP Error 403: Forbidden")
    monkeypatch.setattr(nichex, "fetch_suggest", fake_suggest)
    monkeypatch.setattr(nichex.time, "sleep", lambda s: None)
    monkeypatch.setattr(niche, "search", blocked)
    jid = nichex.new_job("medicare", depth="fast")
    nichex.run_job(nichex.get_job(jid))
    j = nichex.get_job(jid)
    assert j["status"] == "queued" and j["blocked"] == 1 and nichex.next_queued() is None
    j["status"] = "failed"
    nichex._save(j)
    assert nichex.retry(jid) and nichex.next_queued()["id"] == jid


def test_worldwide_market_keeps_foreign_channels(clean_db, monkeypatch):
    now = datetime.now(timezone.utc)
    vids = fake_search("ielts speaking", "relevance", "any", 20)
    chans = {v["channel_id"]: {"subs": 5000, "country": "GB", "created": (now - timedelta(days=3000)).isoformat()} for v in vids}
    cl = {"label": "speaking", "head": "speaking", "keywords": ["ielts speaking"], "strength": 3, "seed": "ielts"}
    assert nichex.evaluate_cluster(dict(cl, market="en-US"), vids, chans, now)["kind"] == "foreign"
    assert nichex.evaluate_cluster(dict(cl, market="en-WW"), vids, chans, now)["kind"] == "topic"
    assert "en-WW" in nichex.MARKETS and nichex.new_job("ielts", "en-WW")
