"""Niche Explorer 2.0 ("مستكشف النيش"): deep, expandable niche research for one seed topic.

Pipeline (all on the server, no paid tools):
  1. Demand map   – YouTube autocomplete (what people actually type), 2 levels deep, with rank-weighted strength.
  2. Structure    – keywords grouped into SUB-NICHES (clusters), tagged with search INTENT and AUDIENCE SEGMENTS.
  3. Supply       – every sub-niche is searched on YouTube like a viewer (yt-dlp), channels read from the API
                    (creation date, subscribers, views) with the token we already have (1 quota unit / 50 channels).
  4. Evidence     – per sub-niche: demand, competition, OPPORTUNITY (small/new channels that out-perform their size),
                    content GAP (results that don't really answer the query, or are old), format and monetization tier.
  5. Verdict      – niche score, EXPANDABILITY (how many viable sub-niches & audiences), and a content roadmap.

Nothing here can promise success: it measures what YouTube shows today and explains every number.
"""
from __future__ import annotations

import json
import math
import random
import re
import statistics
import time
import unicodedata
import uuid
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from urllib.parse import quote_plus

from . import config, db, niche

MARKETS = {
    "en-US": {"hl": "en", "gl": "US", "label": "أمريكا · إنجليزي"},
    "es-US": {"hl": "es", "gl": "US", "label": "أمريكا · إسباني (اللاتينيين)"},
    # worldwide English: same autocomplete, but channels from the UK/Canada/Australia/India... are NOT treated as
    # "audience outside the market" (they are the market)
    "en-WW": {"hl": "en", "gl": "US", "label": "عالمي · إنجليزي (أمريكا + بريطانيا + كندا + أستراليا…)"},
}
DEPTHS = {"fast": {"clusters": 6, "per_search": 30, "expand2": 8, "label": "سريع (حوالي 4 دقايق)"},
          "deep": {"clusters": 10, "per_search": 40, "expand2": 15, "label": "عميق (حوالي 8 دقايق)"},
          "max": {"clusters": 14, "per_search": 50, "expand2": 25, "label": "أقصى عمق (حوالي 15 دقيقة)"}}

PREFIXES = {
    "en": ["how to", "what is", "why", "can", "does", "is", "when", "how much", "best", "do", "should", "where"],
    "es": ["cómo", "qué es", "por qué", "cuánto", "cuándo", "puedo", "se puede", "mejor", "dónde", "es"],
}
SUFFIXES = {
    "en": ["for", "vs", "2026", "2027", "explained", "tips", "mistakes", "for beginners", "for seniors", "in spanish",
           "requirements", "near me", "questions", "update", "news", "calculator", "how", "after"],
    "es": ["para", "2026", "2027", "en español", "requisitos", "preguntas", "explicado", "consejos", "errores",
           "nuevo", "cambios", "cuánto", "paso a paso", "en estados unidos"],
}
STOP = set("""a an the and or of to in on for with at by from is are was were be it its this that you your my me i we our
how what why when where who which can does do did should will would is am vs versus de la el los las y o en para por con
un una del al que es se mi su sus como cómo qué cuánto cuando cuándo donde dónde mejor puedo puede""".split())
GENERIC = set("""2024 2025 2026 2027 2028 new news update updates video videos youtube explained tips guide full best top
today latest easy fast free nuevo nueva nuevos noticias hoy""".split())

LANG_RX = (r"\b(hindi|telugu|tamil|urdu|bangla|bengali|gujarati|punjabi|khmer|vietnamese|arabic|tagalog|filipino|chinese|"
           r"mandarin|cantonese|korean|haitian|creole|portuguese|russian|ukrainian|nepali|marathi|malayalam|kannada|"
           r"french|polish|farsi|persian|amharic|somali|hmong|burmese|swahili|turkish|japanese|italian)\b")
# searches for ads/songs/memes: people look for something they saw, not for an answer -> not a content opportunity
NOISE_RX = (r"\b(commercials?|ads?|advert\w*|jingle|song|lyrics|meme|memes|funny|prank|reaction|tiktok|actor|actress|"
            r"cartoon|asmr|movie|trailer|dog commercial|talking dog)\b")
# politics is a blocked topic on our channels
POLITICS_RX = (r"\b(for all|debate|trump|biden|harris|obama|vance|election|congress\w*|republican\w*|democrat\w*|"
               r"senate|senator|vote|voting|gop|maga|liberal|conservative|politic\w*)\b")
LANG_WORDS = set(re.findall(r"[a-z]+", LANG_RX.split("(", 1)[1]))

# words that describe an ANGLE or AUDIENCE across all topics, not a topic of its own
ANGLE_STEMS = {"mistake", "tip", "explained", "beginner", "senior", "requirement", "question", "error", "consejo",
               "requisito", "pregunta", "explicado", "calculator", "spanish", "espanol", "español", "near", "how",
               "vs", "update", "change", "cambio", "disabled", "veteran", "women", "student", "kid", "famil"}

INTENTS = {
    "how_to": r"\bhow to\b|\bcómo\b|\bcomo\b|step by step|paso a paso|tutorial",
    "question": r"^(what|why|can|does|is|when|should|do|where|which|qué|que|por qué|cuándo|cuando|puedo|se puede)\b|\?",
    "money": r"\$|\bhow much\b|\bcost|\bprice|\bpay\b|\bpaid\b|\bsalary|\bincome|\bamount|\bcuánto|\bcuanto|\bdinero|\bpago",
    "news": r"\b20(2[5-9])\b|\bnew\b|\bupdate|\bchange|\blatest|\bnuevo|\bcambio|\bnoticia",
    "comparison": r"\bvs\b|\bversus\b|\bbest\b|\btop\b|\bcompar|\bmejor\b|\bor\b",
    "problem": r"denied|late|not received|problem|error|scam|rejected|mistake|fail|wrong|lost|stolen|negad|problema|estafa|rechaz",
    "beginner": r"beginner|explained|basics|101|for dummies|first time|principiante|primera vez|explicad",
    "local": r"\bnear me\b|\b(california|texas|florida|new york|illinois|arizona|georgia|nevada|ohio|pennsylvania|carolina|michigan|new jersey|colorado|washington|virginia)\b",
}
INTENT_AR = {"how_to": "إزاي (شرح)", "question": "سؤال", "money": "فلوس/تكلفة", "news": "جديد/تحديث",
             "comparison": "مقارنة/أفضل", "problem": "مشكلة/حل", "beginner": "مبتدئين", "local": "ولاية/مكان"}
SEGMENTS = {
    "seniors": (r"senior|elderly|retire|over (50|55|60|62|65)|\b(50|55|60|62|65)\+|medicare|social security|mayores|jubilad|tercera edad|65 años|50 años",
                "كبار السن والمتقاعدين"),
    "spanish": (r"español|espanol|spanish|en español|latino|hispan", "متحدثين إسباني"),
    "immigrants": (r"immigra|green card|citizenship|naturaliz|visa|daca|uscis|n-400|ciudadan|inmigra|residencia|tarjeta verde",
                   "مهاجرين"),
    "veterans": (r"veteran|\bva\b|military|army|navy|veterano", "قدامى العسكريين"),
    "disabled": (r"disab|ssdi|\bssi\b|handicap|discapacid", "ذوي الإعاقة"),
    "students": (r"student|college|teen|school|university|estudiant|universidad", "طلاب وشباب"),
    "parents": (r"kid|child|parent|family|baby|mom|dad|famil|hijo|niño|mamá|madre", "عائلات وأهالي"),
    "women": (r"\bwomen\b|\bwoman\b|female|mujer", "ستات"),
    "low_income": (r"low income|snap|food stamp|ebt|medicaid|welfare|bajos ingresos|cupones", "دخل محدود"),
    "business": (r"small business|self employ|1099|freelanc|llc|business owner|negocio|autónomo|emprende", "أصحاب مشاريع"),
    "beginners": (r"beginner|first time|newbie|principiante|primera vez", "مبتدئين"),
    "languages": (LANG_RX, "لغات تانية (هندي/عربي/فيتنامي/صيني…)"),
    "states": (INTENTS["local"], "حسب الولاية"),
}
MONEY_TIERS = [
    ("high", 90, "عالي جداً (مالية/تأمين/ضرايب/قانون/قروض)",
     r"insur|tax|irs|loan|mortgage|credit|debt|invest|stock|retire|401k|ira|medicare|social security|ssi|ssdi|lawyer|attorney|legal|bank|finance|seguro|impuesto|préstamo|crédito|inversión|abogado|banco"),
    ("mid_high", 75, "عالي (تعليم/صحة/عقارات/تكنولوجيا/وظايف/سيارات)",
     r"citizenship|test|exam|course|career|job|salary|health|real estate|house|home buy|software|app|tech|car|truck|license|ciudadan|examen|trabajo|salud|casa|licencia|manejo"),
    ("mid", 55, "متوسط (لايف ستايل/طبخ/سفر/how-to عام)",
     r"recipe|cook|travel|diy|fitness|garden|pet|fashion|beauty|receta|viaje|cocina"),
    ("low", 30, "منخفض (ترفيه/ألعاب/مزيكا/ميمز)", r"minecraft|roblox|fortnite|game|gaming|music|song|meme|funny|prank|movie|anime|juego|música|chistes"),
]


# ------------------------------------------------------------------ 1. demand map (autocomplete)
def _norm(t: str) -> str:
    t = unicodedata.normalize("NFKC", (t or "").strip().lower())
    return re.sub(r"\s+", " ", t)


def _strip_accents(t: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")


def parse_suggest(text: str) -> list[str]:
    """YouTube autocomplete answers as JSONP  window.google.ac.h(["q",[["s",0,[512]],...],{}])
    or (client=firefox) as JSON ["q",["s1","s2"]]."""
    if not text:
        return []
    a, b = text.find("["), text.rfind("]")
    if a < 0 or b <= a:
        return []
    try:
        data = json.loads(text[a:b + 1])
    except ValueError:
        return []
    items = data[1] if isinstance(data, list) and len(data) > 1 and isinstance(data[1], list) else []
    out = []
    for it in items:
        s = it[0] if isinstance(it, list) and it else it
        if isinstance(s, str) and s.strip():
            out.append(_norm(s))
    return out


def fetch_suggest(q: str, hl: str, gl: str) -> list[str]:
    from .google.http import request
    url = (f"https://suggestqueries.google.com/complete/search?client=youtube&ds=yt&hl={hl}&gl={gl}"
           f"&ie=utf-8&oe=utf-8&q={quote_plus(q)}")
    r = request("GET", url, timeout=15, retries=1)
    if r.status_code != 200:
        raise RuntimeError(f"autocomplete {r.status_code}")
    try:
        text = r.content.decode("utf-8")
    except UnicodeDecodeError:       # Google answers latin-1 for some languages (español -> espa�ol)
        text = r.content.decode("latin-1")
    return [re.sub(r"\s*@\w+", "", s).strip() for s in parse_suggest(text)]


def expand_keywords(seed: str, market: str, expand2: int, progress=None) -> dict[str, dict]:
    """{keyword: {"strength", "hits", "best_rank", "depth", "from"}}.
    strength = Σ 1/(rank+1) over every autocomplete list it appears in (seen often & near the top = more demand)."""
    m = MARKETS[market]
    lang = m["hl"]
    seed = _norm(seed)
    queries = [seed, seed + " "]
    queries += [f"{seed} {c}" for c in "abcdefghijklmnopqrstuvwxyz"]
    queries += [f"{p} {seed}" for p in PREFIXES[lang]]
    queries += [f"{seed} {s}" for s in SUFFIXES[lang]]
    kw: dict[str, dict] = {}
    errors = 0

    def run(q, depth):
        nonlocal errors
        try:
            sugg = fetch_suggest(q, m["hl"], m["gl"])
        except Exception:
            errors += 1
            return
        for rank, s in enumerate(sugg):
            k = kw.setdefault(s, {"strength": 0.0, "hits": 0, "best_rank": 99, "depth": depth, "from": q})
            k["strength"] += 1 / (rank + 1)
            k["hits"] += 1
            k["best_rank"] = min(k["best_rank"], rank)
            k["depth"] = min(k["depth"], depth)
        time.sleep(0.12)

    for i, q in enumerate(queries, 1):
        run(q, 1)
        if progress and i % 10 == 0:
            progress(f"بجمع الكلمات اللي الناس بتكتبها: {i}/{len(queries)}")
    top = sorted((k for k in kw if k != seed), key=lambda k: kw[k]["strength"], reverse=True)[:expand2]
    for i, k in enumerate(top, 1):
        run(k + " ", 2)
        if progress and i % 5 == 0:
            progress(f"بتعمق في الكلمات الطويلة: {i}/{len(top)}")
    if not kw and errors:
        raise RuntimeError("الاقتراحات بتاعة يوتيوب مش بترد من السيرفر دلوقتي. جرّب بعد شوية.")
    return kw


# ------------------------------------------------------------------ 2. structure
def tokens(t: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9À-ɏ']+", _norm(t)) if w not in STOP]


def _stem(w: str) -> str:
    w = _strip_accents(w)
    if w.endswith(("is", "us", "ss", "ous")):     # illinois, bonus, process
        return w
    for suf in ("ing", "es", "s"):
        if len(w) > 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def _without_seed(k: str, seed: str) -> str:
    if not seed:
        return k
    seed_t = set(tokens(seed)) | set(re.findall(r"[a-z0-9\u00c0-\u024f']+", _norm(seed)))
    return " ".join(w for w in _norm(k).split() if w not in seed_t)


def tag_keyword(k: str, seed: str = "") -> dict:
    """Intent from the whole phrase; audience SEGMENTS only from the words the person added to the seed
    (otherwise 'medicare' would make every keyword 'seniors')."""
    intents = [i for i, rx in INTENTS.items() if re.search(rx, k, re.I)]
    rest = _without_seed(k, seed)
    segs = [s for s, (rx, _) in SEGMENTS.items() if re.search(rx, rest, re.I)]
    flags = [f for f, rx in (("noise", NOISE_RX), ("politics", POLITICS_RX)) if re.search(rx, rest, re.I)]
    return {"intents": intents, "segments": segs, "flags": flags}


def monetization(text: str, seed: str = "") -> dict:
    """The seed decides when it is clear (minecraft = gaming, whatever the keywords say);
    otherwise the tier with the most whole-word hits across the keywords."""
    def hits(t):
        return {key: len(re.findall(r"\b(?:" + rx + r")", t, re.I)) for key, _, _, rx in MONEY_TIERS}
    pick = None
    if seed:
        h = hits(seed)
        pick = max(h, key=h.get) if max(h.values()) else None
    if not pick:
        h = hits(text)
        pick = max(h, key=h.get) if max(h.values()) else None
    for key, score, label, _ in MONEY_TIERS:
        if key == pick:
            return {"tier": key, "score": score, "label": label}
    return {"tier": "mid", "score": 55, "label": "متوسط (مش واضح من الكلمات)"}


def cluster_keywords(kw: dict[str, dict], seed: str, max_clusters: int) -> list[dict]:
    """Sub-niches: each keyword joins the cluster of its most common meaningful word (seed words excluded)."""
    seed_stems = {_stem(w) for w in tokens(seed)}
    content = {k: [_stem(w) for w in tokens(k) if _stem(w) not in seed_stems and w not in GENERIC and len(w) > 2
                   and w not in LANG_WORDS and not re.fullmatch(r"(19|20)\d\d", w)]
               for k in kw if not tag_keyword(k, seed)["flags"]}
    freq = Counter(w for ws in content.values() for w in set(ws))
    heads: dict[str, list[str]] = defaultdict(list)
    for k, ws in content.items():
        cand = [w for w in ws if freq[w] >= 3]
        if not cand:
            heads["_other"].append(k)
            continue
        head = max(cand, key=lambda w: (freq[w], -ws.index(w)))
        heads[head].append(k)
    clusters = []
    for head, ks in heads.items():
        if head == "_other" or len(ks) < 3:
            continue
        ks.sort(key=lambda k: kw[k]["strength"], reverse=True)
        co = Counter(w for k in ks for w in set(content[k]) if w != head)
        second = [w for w, n in co.most_common(2) if n >= 2]
        label_word = next((w for k in ks for w in tokens(k) if _stem(w) == head), head)
        kind = "angle" if head in ANGLE_STEMS else "topic"
        clusters.append({"head": head, "kind": kind, "seed": seed, "label": " · ".join([label_word] + second[:1]),
                         "keywords": ks, "strength": round(sum(kw[k]["strength"] for k in ks), 2)})
    clusters.sort(key=lambda c: c["strength"], reverse=True)
    # merge near-duplicates: spouse/spousal, or a small cluster whose head is the 2nd word of a bigger one
    merged: list[dict] = []
    for c in clusters:
        host = next((m for m in merged if m["head"][:5] == c["head"][:5] or
                     c["head"] in m["label"].split(" · ")[1:] or m["head"] in c["label"].split(" · ")[1:]), None)
        if host:
            host["keywords"] += [k for k in c["keywords"] if k not in host["keywords"]]
            host["keywords"].sort(key=lambda k: kw[k]["strength"], reverse=True)
            host["strength"] = round(host["strength"] + c["strength"], 2)
        else:
            merged.append(c)
    return merged[:max_clusters]


# ------------------------------------------------------------------ 4. evidence per sub-niche
def _med(xs):
    xs = [x for x in xs if isinstance(x, (int, float))]
    return statistics.median(xs) if xs else None


def _pct(n, d):
    return round(100 * n / d) if d else 0


def _clamp(x):
    return max(0, min(100, round(x)))


def evaluate_cluster(cl: dict, videos: list[dict], chans: dict[str, dict], now: datetime) -> dict:
    """Numbers + 0-100 scores for one sub-niche, from the search results of its top queries."""
    seen, vids = set(), []
    for v in videos:
        if v["id"] not in seen:
            seen.add(v["id"])
            vids.append(v)
    n = len(vids)
    for v in vids:
        c = chans.get(v["channel_id"], {})
        v["ch_subs"] = c.get("subs")
        created = niche._parse(c.get("created"))
        v["ch_age_days"] = (now - created).days if created else None
        ts = v.get("timestamp")
        v["age_days"] = max(1, (now - datetime.fromtimestamp(ts, timezone.utc)).days) if ts else None
        v["vpd"] = round(v["views"] / v["age_days"], 1) if v.get("views") is not None and v["age_days"] else None
    views = [v["views"] for v in vids if v.get("views") is not None]
    med_views = _med(views) or 0
    subs = [v["ch_subs"] for v in vids if v.get("ch_subs") is not None]
    known = [v for v in vids if v.get("ch_subs") is not None]
    giants = [v for v in known if v["ch_subs"] >= 1_000_000]
    small = [v for v in known if v["ch_subs"] < 100_000]
    outliers = [v for v in small if (v.get("views") or 0) >= max(3 * (v["ch_subs"] or 1), 10_000)]
    new_ch = [v for v in vids if v.get("ch_age_days") is not None and v["ch_age_days"] <= 548]
    new_winners = [v for v in new_ch if (v.get("views") or 0) >= max(med_views, 10_000)]
    dated = [v for v in vids if v.get("age_days")]
    recent = [v for v in dated if v["age_days"] <= 365]
    ch_counts = Counter(v["channel_id"] for v in vids)
    top3 = sum(c for _, c in ch_counts.most_common(3))
    head_kw = cl["keywords"][:3]
    q_tokens = [set(_stem(w) for w in tokens(k)) for k in head_kw]

    def answers(v):
        tt = set(_stem(w) for w in tokens(v["title"]))
        return any(len(q & tt) >= max(1, len(q) - 1) for q in q_tokens if q)
    top20 = vids[:20]
    match_pct = _pct(sum(1 for v in top20 if answers(v)), len(top20))
    shorts_pct = _pct(sum(1 for v in top20 if v.get("short")), len(top20))
    winners = sorted([v for v in vids if v.get("views")], key=lambda v: v["views"], reverse=True)[:10]
    win_dur = _med([v["duration"] for v in winners if v.get("duration") and not v.get("short")])
    vpds = [v["vpd"] for v in vids if v.get("vpd")]
    money = monetization(" ".join(cl["keywords"][:30]), cl.get("seed", ""))
    # navigational: people are looking for ONE channel/brand by name (e.g. "medicare school") -> not an opening
    head = cl.get("head", "")
    kind = cl.get("kind", "topic")
    if head and len(top20) >= 5:
        top_ch, top_n = Counter(v["channel_id"] for v in top20).most_common(1)[0]
        top_name = next((v.get("channel") or "" for v in top20 if v["channel_id"] == top_ch), "")
        if top_n / len(top20) >= 0.25 and head in _strip_accents(_norm(top_name)).replace(" ", ""):
            kind = "brand"
    # audience outside the US (e.g. an Indian cosmetics brand also called "medicare"): channel country from the API
    countries = [chans.get(v["channel_id"], {}).get("country") for v in top20]
    countries = [c for c in countries if c]
    foreign_pct = _pct(sum(1 for c in countries if c != "US"), len(countries)) if len(countries) >= 5 else None
    if cl.get("market", "en-US") == "en-US" and foreign_pct is not None and foreign_pct >= 50 and kind == "topic":
        kind = "foreign"

    demand = _clamp(0.75 * min(100, 18 * math.log10(1 + med_views)) + 0.25 * min(100, 12 * cl["strength"]))
    competition = _clamp(0.45 * _pct(len(giants), len(known) or 1) +
                         0.35 * min(100, 20 * math.log10(1 + (_med(subs) or 0))) +
                         0.20 * _pct(top3, n))
    opportunity = _clamp(170 * (len(outliers) / n if n else 0) + min(30, 7 * len({v['channel_id'] for v in new_winners}))
                         + 0.2 * _pct(len(small), len(known) or 1))
    if len(dated) >= 5:
        gap = _clamp(0.6 * (100 - match_pct) + 0.4 * (100 - _pct(len(recent), len(dated))))
    else:                            # no dates -> judge only by how well results answer the query
        gap = _clamp(100 - match_pct)
    score = _clamp(0.28 * demand + 0.27 * opportunity + 0.20 * (100 - competition) + 0.15 * gap + 0.10 * money["score"])
    tags = Counter()
    segs = Counter()
    for k in cl["keywords"]:
        t = tag_keyword(k, cl.get("seed", ""))
        tags.update(t["intents"])
        segs.update(t["segments"])
    return {
        "label": cl["label"], "head": cl["head"], "kind": kind, "keywords": cl["keywords"], "keyword_count": len(cl["keywords"]),
        "autocomplete_strength": cl["strength"], "queries_searched": sorted({v["query"] for v in videos}),
        "results": n, "median_views": int(med_views), "p75_views": int(sorted(views)[int(0.75 * (len(views) - 1))]) if views else 0,
        "median_views_per_day": _med(vpds), "recent_results_pct": _pct(len(recent), len(dated) or 1),
        "median_result_age_days": _med([v["age_days"] for v in dated]),
        "title_match_pct": match_pct, "giants_pct": _pct(len(giants), len(known) or 1),
        "median_channel_subs": _med(subs), "top3_channels_share_pct": _pct(top3, n), "distinct_channels": len(ch_counts),
        "small_channels_pct": _pct(len(small), len(known) or 1), "outliers": len(outliers),
        "new_channels": len({v['channel_id'] for v in new_ch}), "new_winners": len({v['channel_id'] for v in new_winners}),
        "shorts_pct": shorts_pct, "foreign_channels_pct": foreign_pct, "winner_median_minutes": round(win_dur / 60, 1) if win_dur else None,
        "monetization": money, "intents": dict(tags.most_common()), "segments": dict(segs.most_common()),
        "scores": {"demand": demand, "competition": competition, "opportunity": opportunity, "gap": gap,
                   "monetization": money["score"], "total": score},
        "outlier_videos": [_vrow(v) for v in sorted(outliers, key=lambda v: (v["views"] or 0) / max(v["ch_subs"] or 1, 1),
                                                     reverse=True)[:8]],
        "top_videos": [_vrow(v) for v in winners[:8]],
        "explain": _explain_cluster(med_views, cl, match_pct, recent, dated, giants, known, outliers, new_winners, n),
    }


def _vrow(v):
    return {k: v.get(k) for k in ("id", "title", "channel", "channel_id", "views", "ch_subs", "ch_age_days", "age_days",
                                  "vpd", "duration", "short", "thumbnail")} | {
        "ratio": round((v.get("views") or 0) / max(v.get("ch_subs") or 1, 1), 1) if v.get("ch_subs") else None}


def _explain_cluster(med, cl, match, recent, dated, giants, known, outliers, new_winners, n):
    out = [f"الطلب: الفيديو العادي في نتايج البحث بيجيب {int(med):,} مشاهدة، و{len(cl['keywords'])} جملة بحث فعلية من اقتراحات يوتيوب."]
    out.append(f"المنافسة: {_pct(len(giants), len(known) or 1)}% من النتايج لقنوات فوق مليون مشترك.")
    if outliers:
        out.append(f"الفرصة: {len(outliers)} فيديو من قنوات صغيرة (أقل من 100 ألف) جاب 3 أضعاف مشتركينها أو أكتر: يوتيوب بيدّي فرصة للصغيرين هنا.")
    else:
        out.append("الفرصة: مفيش قنوات صغيرة بتكسب فوق حجمها في النتايج دي.")
    if new_winners:
        out.append(f"{len({v['channel_id'] for v in new_winners})} قناة عمرها أقل من سنة ونص جابت مشاهدات فوق المتوسط.")
    out.append(f"الفجوة: {100 - match}% من أول 20 نتيجة مش بترد على البحث بالظبط، و{_pct(len(recent), len(dated) or 1)}% بس منهم نزلوا آخر سنة.")
    return out


# ------------------------------------------------------------------ 5. verdict & roadmap
def niche_verdict(seed: str, kw: dict, subs: list[dict]) -> dict:
    topics = [c for c in subs if c.get("kind") == "topic"]
    brands = [c for c in subs if c.get("kind") == "brand"]
    angles = [c for c in subs if c.get("kind") == "angle"]
    viable = [c for c in topics if c["scores"]["total"] >= 55]
    strong = [c for c in topics if c["scores"]["total"] >= 65]
    seg_counts = Counter()
    int_counts = Counter()
    flagged = Counter()
    for k in kw:
        t = tag_keyword(k, seed)
        flagged.update(t["flags"])
        seg_counts.update(t["segments"])
        int_counts.update(t["intents"])
    segs_ok = [s for s, n in seg_counts.items() if n >= 3 and s != "states"]
    top5 = sorted((c["scores"]["total"] for c in (topics or subs)), reverse=True)[:5]
    core = sum(top5) / len(top5) if top5 else 0
    money = monetization(" ".join(list(kw)[:80]), seed)
    expand = _clamp(min(60, 8 * len(viable)) + min(25, 5 * len(segs_ok)) + min(5, 2 * len(angles)) + min(10, len(kw) / 40))
    score = _clamp(0.45 * core + 0.30 * expand + 0.25 * money["score"])
    verdict = ("🟢 نيش قوي وقابل للتوسع: يستاهل قناة" if score >= 65 and len(viable) >= 4 else
               "🟢 نيش كويس: ابدأ بالفروع الأقوى" if score >= 55 else
               "🟡 ممكن، بس محتاج محتوى أحسن بكتير من الموجود" if score >= 45 else
               "🔴 صعب: المنافسة أو الطلب مش في صالحك دلوقتي")
    pillars = [c for c in sorted(topics or subs, key=lambda c: c["scores"]["total"], reverse=True)
               if c["scores"]["demand"] >= 45][:3]
    expansion = [c for c in sorted(topics or subs, key=lambda c: c["scores"]["total"], reverse=True)
                 if c not in pillars and c["scores"]["total"] >= 45][:6]
    plan = []
    for c in pillars:
        ideas = sorted(c["keywords"], key=lambda k: kw.get(k, {}).get("strength", 0), reverse=True)[:6]
        plan.append({"sub_niche": c["label"], "why": c["explain"][2] if len(c["explain"]) > 2 else "",
                     "format": ("شورتس + طويل" if c["shorts_pct"] >= 30 else "فيديوهات طويلة"),
                     "length_minutes": c["winner_median_minutes"], "first_videos": ideas})
    reasons = [
        f"أقوى 5 فروع متوسطهم {round(core)}/100.",
        f"{len(viable)} فرع فرعي قابل للنجاح (55+) منهم {len(strong)} قوي (65+): ده مقياس قابلية التوسع.",
        f"{len(segs_ok)} شريحة جمهور واضحة في كلمات البحث: " + "، ".join(SEGMENTS[s][1] for s in segs_ok[:6]) + ("" if segs_ok else "—"),
        f"قيمة الإعلانات: {money['label']}.",
        ("زوايا بتنفع مع كل الفروع: " + "، ".join(c["label"] for c in angles) + ".") if angles else "",
        f"عالم الكلمات: {len(kw)} جملة بحث حقيقية من اقتراحات يوتيوب.",
        ("اتشالوا من التحليل: " + "، ".join(f"{n} جملة {'سياسة (ممنوع عندنا)' if f == 'politics' else 'إعلانات/أغاني/ميمز'}"
                                         for f, n in flagged.items()) + ".") if flagged else "",
        ("فروع جمهورها برا أمريكا (أغلب القنوات اللي طالعة فيها مش أمريكية): "
         + "، ".join(c["label"] for c in subs if c.get("kind") == "foreign") + ".")
        if any(c.get("kind") == "foreign" for c in subs) else "",
        ("فروع هي في الحقيقة اسم قناة أو براند (الناس بتدور عليها بالاسم، مش فرصة): "
         + "، ".join(c["label"] for c in brands) + ".") if brands else "",
    ]
    return {"score": score, "verdict": verdict, "core": round(core), "expandability": expand,
            "viable_sub_niches": len(viable), "strong_sub_niches": len(strong), "keyword_universe": len(kw),
            "segments": {s: {"label": SEGMENTS[s][1], "keywords": n} for s, n in seg_counts.most_common()},
            "intents": {i: {"label": INTENT_AR[i], "keywords": n} for i, n in int_counts.most_common()},
            "monetization": money, "reasons": [r for r in reasons if r],
            "angles": [{"label": c["label"], "score": c["scores"]["total"], "keywords": c["keywords"][:6]} for c in angles],
            "roadmap": {"pillars": plan, "expansion": [{"sub_niche": c["label"], "score": c["scores"]["total"],
                                                        "keywords": c["keywords"][:5]} for c in expansion]}}


# ------------------------------------------------------------------ talking to YouTube politely
class Blocked(Exception):
    """YouTube refused the server's searches (HTTP 403/429 or 'confirm you're not a bot')."""


BLOCK_RX = re.compile(r"\b(403|429)\b|forbidden|too many requests|not a bot|sign in to confirm", re.I)


def yt_search(q: str, limit: int) -> list[dict]:
    """niche.search with a human-ish pace; on a block: wait 1.5 min, then 4 min, then give up (Blocked)."""
    for wait in (90, 240, None):
        try:
            res = niche.search(q, "relevance", "any", limit)   # English UI: upload dates parse reliably
            time.sleep(random.uniform(5, 9))
            return res
        except Exception as e:
            if not BLOCK_RX.search(str(e)):
                raise
            if wait is None:
                raise Blocked(str(e)[:200])
            time.sleep(wait)


# ------------------------------------------------------------------ job
def reports_dir():
    return config.DATA_DIR / "explore_reports"


def new_job(seed: str, market: str = "en-US", depth: str = "deep", name: str = "") -> str:
    seed = _norm(seed)
    if not seed or len(seed) < 2:
        raise ValueError("اكتب النيش (كلمة أو جملة قصيرة)")
    jid = time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:5]
    job = {"id": jid, "seed": seed, "name": (name or seed)[:60], "market": market if market in MARKETS else "en-US",
           "depth": depth if depth in DEPTHS else "deep", "status": "queued", "progress": "في الطابور",
           "created": time.time(), "error": ""}
    db.kv_set(f"xjob:{jid}", job)
    db.kv_set("xjobs", ([jid] + db.kv_get("xjobs", []))[:100])
    time.sleep(0.001)
    return jid


def new_batch(text: str, market: str, depth: str) -> list[str]:
    """One niche per line; optional 'name: seed' or '# name' lines are just the seed."""
    ids = []
    for line in (text or "").splitlines():
        line = line.strip().lstrip("#").strip()
        if not line:
            continue
        name, _, seed = line.partition(":") if ":" in line else ("", "", line)
        ids.append(new_job(seed.strip() or name.strip(), market, depth, name.strip()))
    if not ids:
        raise ValueError("اكتب نيش واحد على الأقل")
    return ids[:20]


def get_job(jid):
    return db.kv_get(f"xjob:{jid}")


def list_jobs():
    return [j for j in (get_job(i) for i in db.kv_get("xjobs", [])) if j]


def next_queued():
    now = time.time()
    for j in reversed(list_jobs()):
        if j["status"] == "queued" and j.get("not_before", 0) <= now:
            return j
    return None


def retry(jid) -> bool:
    j = get_job(jid)
    if j and j["status"] == "failed":
        _save(j, status="queued", progress="في الطابور (إعادة)", error="", blocked=0, not_before=0)
        return True
    return False


def cancel(jid):
    j = get_job(jid)
    if j and j["status"] == "queued":
        _save(j, status="cancelled", progress="اتلغى")
        return True
    return False


class Wiped(Exception):
    """The user pressed «امسح كل حاجة» while this job was running."""


def _save(job, **kw):
    if job.get("status") == "running" and job["id"] not in db.kv_get("xjobs", []):
        raise Wiped()
    job.update(kw)
    db.kv_set(f"xjob:{job['id']}", job)


def wipe_all() -> int:
    """Forget every job (queued, running, done) and delete their local reports."""
    ids = db.kv_get("xjobs", [])
    db.kv_set("xjobs", [])
    for i in ids:
        db.kv_set(f"xjob:{i}", None)
    d = reports_dir()
    if d.exists():
        for f in d.iterdir():
            if f.is_file():
                f.unlink(missing_ok=True)
    return len(ids)


def run_job(job: dict) -> dict:
    cfg = DEPTHS[job["depth"]]
    market = MARKETS[job["market"]]
    _save(job, status="running", progress="بجمع اللي الناس بتدور عليه…", started=time.time())
    warnings: list[str] = []
    try:
        kw = expand_keywords(job["seed"], job["market"], cfg["expand2"], progress=lambda t: _save(job, progress=t))
        clusters = cluster_keywords(kw, job["seed"], cfg["clusters"])
        for c in clusters:
            c["market"] = job["market"]
        if not clusters:
            raise RuntimeError("الكلمات قليلة أوي علشان تتقسم لفروع. جرّب كلمة أعم شوية.")
        all_videos: list[dict] = []
        per = {}
        for i, cl in enumerate(clusters, 1):
            _save(job, progress=f"ببحث في يوتيوب: فرع {i}/{len(clusters)} «{cl['label']}»")
            vids = []
            for q in cl["keywords"][:2]:
                try:
                    vids += yt_search(q, cfg["per_search"])
                except Blocked:
                    raise
                except Exception as e:
                    warnings.append(f"«{q}»: {str(e)[:120]}")
            per[cl["head"]] = vids
            all_videos += vids
        try:
            seed_vids = yt_search(job["seed"], cfg["per_search"])
        except Blocked:
            raise
        except Exception as e:
            seed_vids = []
            warnings.append(f"البحث الأساسي: {str(e)[:120]}")
        all_videos += seed_vids
        if not all_videos:
            raise RuntimeError("يوتيوب مارجّعش نتايج بحث للسيرفر. " + " · ".join(warnings[:2]))
        ids = sorted({v["channel_id"] for v in all_videos})
        _save(job, progress=f"بجيب بيانات {len(ids)} قناة…")
        try:
            chans = niche.channels_info(ids)
        except Exception as e:
            chans = {}
            warnings.append(f"بيانات القنوات: {str(e)[:150]}")
        if not chans:
            warnings.append("من غير بيانات القنوات (المشتركين وتاريخ الإنشاء) التحليل أضعف: اتأكد إن قناة يوتيوب مربوطة.")
        now = datetime.now(timezone.utc)
        _save(job, progress="بحلل الفروع…")
        subs = [evaluate_cluster(cl, per[cl["head"]], chans, now) for cl in clusters if per.get(cl["head"])]
        subs.sort(key=lambda c: c["scores"]["total"], reverse=True)
        verdict = niche_verdict(job["seed"], kw, subs)
        seed_eval = evaluate_cluster({"label": job["seed"], "head": "_seed", "keywords": [job["seed"]],
                                      "strength": kw.get(job["seed"], {}).get("strength", 0)}, seed_vids, chans, now) if seed_vids else None
        new_channels = _new_channels(all_videos, chans, now)
        keywords = sorted(({"keyword": k, **v, **tag_keyword(k, job["seed"]),
                            "sub_niche": next((c["label"] for c in subs if k in c["keywords"]), "")}
                           for k, v in kw.items()), key=lambda r: r["strength"], reverse=True)
        rep = {"job": {k: job.get(k) for k in ("id", "seed", "name", "market", "depth")},
               "generated": now.isoformat(), "warnings": warnings, "niche": verdict, "seed": seed_eval,
               "sub_niches": subs, "keywords": keywords, "new_channels": new_channels,
               "how_to_read": "Each sub-niche score = 0.28 demand + 0.27 opportunity + 0.20 (100-competition) + "
                              "0.15 gap + 0.10 monetization. Opportunity = small channels (<100k subs) with >=3x their "
                              "subs in views + new channels (<18 months) above median. Gap = results that don't match "
                              "the query + old results. Niche score = 0.45 core (top-5 sub-niches) + 0.30 "
                              "expandability + 0.25 monetization."}
        _save(job, progress="بحفظ التقرير…")
        reports_dir().mkdir(parents=True, exist_ok=True)
        (reports_dir() / f"{job['id']}.json").write_text(json.dumps(rep, ensure_ascii=False, default=str), encoding="utf-8")
        try:
            export_xlsx(rep, reports_dir() / f"{job['id']}.xlsx")
        except Exception as e:
            warnings.append(f"Excel: {e}")
        _to_drive(job, rep)
        _save(job, status="done", finished=time.time(), score=verdict["score"],
              progress=f"خلص: {len(subs)} فرع · {len(kw)} كلمة · الدرجة {verdict['score']}/100")
        return rep
    except Wiped:
        return {}
    except Blocked:
        tries = job.get("blocked", 0) + 1
        if tries > 3:
            _save(job, status="failed", progress="فشل", finished=time.time(),
                  error="يوتيوب رافض بحث السيرفر بقاله فترة. استنى كام ساعة واضغط «أعد المحاولة».")
            return {}
        at = time.time() + 45 * 60 * tries
        _save(job, status="queued", blocked=tries, not_before=at,
              progress=f"يوتيوب طلب نهدّى شوية. هيكمّل لوحده الساعة {time.strftime('%H:%M', time.localtime(at + 2 * 3600))} (محاولة {tries}/3)")
        return {}
    except Exception as e:
        if job["id"] not in db.kv_get("xjobs", []):
            return {}
        _save(job, status="failed", progress="فشل", error=str(e)[:400], finished=time.time())
        raise
    finally:
        db.kv_set("niche_last_done", time.time())


def _new_channels(videos, chans, now):
    best: dict[str, dict] = {}
    for v in videos:
        c = chans.get(v["channel_id"])
        created = niche._parse((c or {}).get("created"))
        if not c or not created or (now - created).days > 548:
            continue
        b = best.setdefault(v["channel_id"], {"channel_id": v["channel_id"], "name": c.get("title") or v["channel"],
                                              "handle": c.get("handle"), "created": created.date().isoformat(),
                                              "age_days": (now - created).days, "subs": c.get("subs"),
                                              "total_views": c.get("total_views"), "videos": c.get("videos"),
                                              "avatar": c.get("avatar"), "best": None, "hits": 0})
        b["hits"] += 1
        if not b["best"] or (v.get("views") or 0) > (b["best"].get("views") or 0):
            b["best"] = {k: v.get(k) for k in ("id", "title", "views", "duration", "short", "thumbnail")}
    out = list(best.values())
    for b in out:
        b["views_per_day"] = round((b["total_views"] or 0) / max(b["age_days"], 1))
        b["url"] = f"https://www.youtube.com/{b['handle']}" if b.get("handle") else f"https://www.youtube.com/channel/{b['channel_id']}"
    return sorted(out, key=lambda b: b["views_per_day"], reverse=True)[:40]


def load_report(jid):
    p = reports_dir() / f"{jid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def _to_drive(job, rep):
    try:
        if not (config.OFFLINE or config.load_token("drive")):
            return
        from .google.drive import get_drive
        from .pipeline import ensure_drive_folders
        drive = get_drive()
        root = ensure_drive_folders(drive, config.load_settings())["_system"]
        folder = drive.ensure_folder("niche_reports", root)
        slug = re.sub(r"[^\w-]+", "-", job.get("name") or job["seed"])[:40].strip("-") or "niche"
        drive.write_json(folder, f"explore-{slug}-{job['id']}.json", rep)
    except Exception as e:
        rep.setdefault("warnings", []).append(f"Drive: {str(e)[:150]}")


def export_xlsx(rep, path):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill

    def head(ws, cols):
        ws.append(cols)
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="1F2937")
        ws.sheet_view.rightToLeft = True
        ws.freeze_panes = "B2"

    wb = Workbook()
    n = rep["niche"]
    s = wb.active
    s.title = "الخلاصة"
    s.sheet_view.rightToLeft = True
    for row in [("النيش", rep["job"]["seed"]), ("السوق", MARKETS[rep["job"]["market"]]["label"]),
                ("الدرجة", n["score"]), ("الحكم", n["verdict"]), ("قابلية التوسع", n["expandability"]),
                ("فروع قابلة للنجاح", n["viable_sub_niches"]), ("فروع قوية", n["strong_sub_niches"]),
                ("عدد الكلمات", n["keyword_universe"]), ("قيمة الإعلانات", n["monetization"]["label"])] + \
            [("سبب", r) for r in n["reasons"]]:
        s.append(list(row))
    s.column_dimensions["A"].width = 20
    s.column_dimensions["B"].width = 110
    f = wb.create_sheet("الفروع")
    cols = [("label", "الفرع"), ("total", "الدرجة"), ("demand", "الطلب"), ("opportunity", "الفرصة"), ("competition", "المنافسة"),
            ("gap", "الفجوة"), ("keyword_count", "كلمات"), ("median_views", "وسيط المشاهدات"), ("giants_pct", "% كبار"),
            ("small_channels_pct", "% قنوات صغيرة"), ("outliers", "فيديوهات فوق حجمها"), ("new_winners", "قنوات جديدة كسبت"),
            ("title_match_pct", "% نتايج بترد على البحث"), ("recent_results_pct", "% نتايج آخر سنة"),
            ("shorts_pct", "% شورتس"), ("winner_median_minutes", "مدة الناجح (د)"), ("money", "الإعلانات")]
    head(f, [h for _, h in cols])
    for c in rep["sub_niches"]:
        sc = c["scores"]
        f.append([sc.get(k) if k in sc else (c["monetization"]["label"] if k == "money" else c.get(k)) for k, _ in cols])
    f.column_dimensions["A"].width = 30
    k = wb.create_sheet("الكلمات")
    head(k, ["الكلمة", "الفرع", "القوة", "أحسن ترتيب", "المستوى", "النية", "الشريحة"])
    for r in rep["keywords"]:
        k.append([r["keyword"], r["sub_niche"], round(r["strength"], 2), r["best_rank"] + 1, r["depth"],
                  "، ".join(INTENT_AR[i] for i in r["intents"]), "، ".join(SEGMENTS[s_][1] for s_ in r["segments"])])
    k.column_dimensions["A"].width = 55
    o = wb.create_sheet("فيديوهات فوق حجمها")
    head(o, ["الفرع", "العنوان", "القناة", "مشتركين", "مشاهدات", "× مشتركين", "الرابط"])
    for c in rep["sub_niches"]:
        for v in c["outlier_videos"]:
            o.append([c["label"], v["title"], v["channel"], v["ch_subs"], v["views"], v["ratio"],
                      f"https://www.youtube.com/watch?v={v['id']}"])
    o.column_dimensions["B"].width = 60
    nc = wb.create_sheet("قنوات جديدة")
    head(nc, ["القناة", "اتعملت", "عمرها (يوم)", "مشتركين", "مشاهدات", "مشاهدات/يوم", "فيديوهات", "الرابط"])
    for c in rep["new_channels"]:
        nc.append([c["name"], c["created"], c["age_days"], c["subs"], c["total_views"], c["views_per_day"], c["videos"], c["url"]])
    nc.column_dimensions["A"].width = 30
    p = wb.create_sheet("خطة البداية")
    p.sheet_view.rightToLeft = True
    for pl in n["roadmap"]["pillars"]:
        p.append([f"فرع أساسي: {pl['sub_niche']}", pl["format"], pl["length_minutes"]])
        for idea in pl["first_videos"]:
            p.append(["", idea])
        p.append([])
    for e in n["roadmap"]["expansion"]:
        p.append([f"توسع لاحقاً: {e['sub_niche']}", e["score"], " | ".join(e["keywords"])])
    p.column_dimensions["A"].width = 40
    p.column_dimensions["B"].width = 60
    wb.save(path)


# ------------------------------------------------------------------ comparing several explored niches
def combine(reps: list[dict]) -> dict:
    """Light package of several niches for Claude: ranking + each niche's sub-niches and roadmap."""
    items = []
    for r in reps:
        n = r["niche"]
        items.append({
            "seed": r["job"]["seed"], "name": r["job"].get("name"), "market": r["job"]["market"],
            "score": n["score"], "verdict": n["verdict"], "core": n["core"], "expandability": n["expandability"],
            "viable_sub_niches": n["viable_sub_niches"], "keyword_universe": n["keyword_universe"],
            "monetization": n["monetization"]["label"], "segments": n["segments"], "reasons": n["reasons"],
            "roadmap": n["roadmap"],
            "sub_niches": [{k: c.get(k) for k in ("label", "scores", "keyword_count", "median_views", "giants_pct",
                                                  "small_channels_pct", "outliers", "new_winners", "title_match_pct",
                                                  "recent_results_pct", "shorts_pct", "winner_median_minutes", "explain")}
                           | {"keywords": c["keywords"][:12]} for c in r["sub_niches"]],
            "new_channels": [{k: c.get(k) for k in ("name", "created", "subs", "views_per_day", "url")} for c in r["new_channels"][:10]],
        })
    items.sort(key=lambda x: x["score"], reverse=True)
    return {"generated": datetime.now(timezone.utc).isoformat(), "count": len(items),
            "ranking": [{"rank": i + 1, "seed": x["seed"], "score": x["score"], "verdict": x["verdict"],
                         "viable_sub_niches": x["viable_sub_niches"]} for i, x in enumerate(items)],
            "niches": items}


def save_to_drive(name: str, data: dict) -> bool:
    try:
        if not (config.OFFLINE or config.load_token("drive")):
            return False
        from .google.drive import get_drive
        from .pipeline import ensure_drive_folders
        drive = get_drive()
        root = ensure_drive_folders(drive, config.load_settings())["_system"]
        drive.write_json(drive.ensure_folder("niche_reports", root), name, data)
        return True
    except Exception:
        return False
