"""Shared helpers for the lab's writing tools (lab-corpus, lab-rewrite): agent calls, costs, style statistics, copy guard.

Each agent is a separate `claude -p` call with no tools (everything it needs is in the prompt), its own model, effort
and budget. Answers are cached next to their prompts, so a rerun in the same folder resumes where it stopped.
"""
import json, pathlib, re, subprocess, threading

COSTS, COST_LOCK = [], threading.Lock()


def call(spec, prompt, label, out_dir, timeout=1800):
    """spec = (model, effort, budget_usd, pass_name). Returns the JSON object in the answer's ```json block."""
    model, effort, budget, pass_name = spec
    cmd = ["claude", "-p", "--model", model, "--effort", effort, "--max-budget-usd", str(budget),
           "--output-format", "json", "--tools", "", "--strict-mcp-config", "--no-session-persistence"]
    calls = pathlib.Path(out_dir) / "calls"
    calls.mkdir(parents=True, exist_ok=True)
    pf, rf = calls / f"{label}.prompt.md", calls / f"{label}.result.md"
    if pf.exists() and rf.exists() and pf.read_text(encoding="utf-8") == prompt:   # resume: same prompt, answer on disk
        got = parse_json(rf.read_text(encoding="utf-8"))
        if got is not None:
            return got
    pf.write_text(prompt, encoding="utf-8")
    for attempt in range(2):
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout)
        try:
            out = json.loads(r.stdout)
        except ValueError:
            out = {"result": r.stdout + r.stderr[-1500:], "total_cost_usd": 0}
        with COST_LOCK:
            COSTS.append((pass_name, label, out.get("total_cost_usd") or 0, model))
        txt = out.get("result", "") or ""
        rf.write_text(txt, encoding="utf-8")
        got = parse_json(txt)
        if got is not None:
            return got
        print(f"  ! {label}: no valid JSON (attempt {attempt + 1}); status {out.get('subtype')}", flush=True)
    raise RuntimeError(f"{label}: no valid JSON")


def parse_json(txt):
    for pat in (r"```json\s*(\{.*\})\s*```", r"(\{.*\})"):
        m = re.search(pat, txt, re.S)
        if m:
            try:
                return json.loads(m.group(1))
            except ValueError:
                continue
    return None


def fill(path, **kw):
    t = pathlib.Path(path).read_text(encoding="utf-8")
    for k, v in kw.items():
        t = t.replace(f"<<{k}>>", str(v))
    return t


def total_cost():
    return sum(c[2] for c in COSTS)


def cost_by_pass():
    by = {}
    for p, _, c, _ in COSTS:
        by[p] = by.get(p, 0) + c
    return by


# ----------------------------------------------------------------------------- text and style statistics
def plain(text):
    """LaTeX paragraph -> plain words (math as X, citations and references dropped)."""
    t = re.sub(r"\$[^$]*\$", " X ", text)
    t = re.sub(r"\\(?:cite[tp]?\*?|ref|eqref|autoref|cref|Cref|label|url|href)(?:\[[^\]]*\])?\{[^}]*\}", " ", t)
    t = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?(\{([^}]*)\})?", lambda m: " " + (m.group(3) or "") + " ", t)
    t = re.sub(r"[{}~\\]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def sentences(t):
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", t) if len(s.split()) > 2]


CONNECTORS = r"\b(because|since|thus|therefore|hence|so that|so|however|whereas|while|which|although|though|yet|instead|in turn|by contrast|in contrast|rather|unlike|as a result|consequently|that is|for example|for instance|this means|it follows)\b"
HEDGES = r"\b(may|might|could|suggest(s|ed)?|likely|possibly|perhaps|appears? to|seems? to|potentially|presumably)\b"
# Phrases that mark machine-written prose. Counted, reported and fed to the readers; the rewrite is told to avoid them.
AI_TELLS = [
    r"\bcrucial(ly)?\b", r"\bnotably\b", r"\bimportantly\b", r"\bdelve[sd]?\b", r"\blandscape of\b", r"\btapestry\b", r"\bintricate\b",
    r"\bunderscor(e|es|ed|ing)\b", r"\bhighlight(s|ed|ing)? the (importance|need|role)\b", r"\bplays? an? (crucial|key|pivotal|vital|central) role\b",
    r"\bpivotal\b", r"\bleverag(e|es|ed|ing)\b", r"\bfurthermore\b", r"\bmoreover\b", r"\bit is worth noting\b", r"\bshed(s|ding)? (new )?light\b",
    r"\bpav(e|es|ing) the way\b", r"\ba testament to\b", r"\bin summary\b", r"\bseamless(ly)?\b", r"\brobust(ly)? (framework|understanding)\b",
    r", (making|enabling|allowing|highlighting|underscoring|suggesting|demonstrating|revealing) (it|them|us|the|a)\b",
    r"\bnot only\b[^.]{0,80}\bbut also\b", r"\b(novel|groundbreaking|unprecedented)\b",
]


def style_stats(paragraphs):
    """Computed style indicators for a list of LaTeX/plain paragraphs."""
    text = " \n".join(plain(p) for p in paragraphs)
    sents = sentences(text)
    words = re.findall(r"[A-Za-z][A-Za-z\-']*", text)
    n = max(1, len(words))
    lens = [len(s.split()) for s in sents] or [0]
    mean = sum(lens) / len(lens)
    sd = (sum((x - mean) ** 2 for x in lens) / len(lens)) ** 0.5
    srt = sorted(lens)
    pct = lambda q: srt[min(len(srt) - 1, int(q * len(srt)))]
    tells = {}
    for pat in AI_TELLS:
        k = len(re.findall(pat, text, re.I))
        if k:
            tells[pat] = k
    return {"words": len(words), "sentences": len(sents), "sent_mean": round(mean, 1), "sent_sd": round(sd, 1),
            "sent_p10": pct(0.1), "sent_p90": pct(0.9),
            "short_share": round(sum(x < 12 for x in lens) / len(lens), 2), "long_share": round(sum(x > 35 for x in lens) / len(lens), 2),
            "connectors_per_100": round(100 * len(re.findall(CONNECTORS, text, re.I)) / n, 2),
            "we_per_100": round(100 * len(re.findall(r"\b(we|our|us)\b", text, re.I)) / n, 2),
            "hedges_per_100": round(100 * len(re.findall(HEDGES, text, re.I)) / n, 2),
            "ai_tells_per_1000": round(1000 * sum(tells.values()) / n, 2), "ai_tells": tells,
            "para_words": round(len(words) / max(1, len(paragraphs)), 1)}


def ai_tells_in(text):
    t = plain(text)
    return [m.group(0) for pat in AI_TELLS for m in re.finditer(pat, t, re.I)]


# ----------------------------------------------------------------------------- copy guard
def ngram_index(texts, n=8):
    idx = set()
    for t in texts:
        w = re.findall(r"[a-z0-9]+", plain(t).lower())
        idx.update(tuple(w[i:i + n]) for i in range(len(w) - n + 1))
    return idx


def copied_spans(text, idx, n=8):
    """Runs of n or more words shared with the reference texts (the exemplars the writer saw)."""
    w = re.findall(r"[a-z0-9]+", plain(text).lower())
    hits, i = [], 0
    while i <= len(w) - n:
        if tuple(w[i:i + n]) in idx:
            j = i + n
            while j < len(w) and tuple(w[j - n + 1:j + 1]) in idx:
                j += 1
            hits.append(" ".join(w[i:j])); i = j
        else:
            i += 1
    return hits
