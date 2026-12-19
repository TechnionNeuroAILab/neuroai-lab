---
name: evaluate
description: Evaluate a Neuro-AI lab project against its TARGET.md - computed checks, readiness, metrics, the ten best-fitting journals and the relevance of every claim and hypothesis to the paper target. Use when asked to evaluate, assess, review or score a lab project.
---

# evaluate

> `<plugin root>` is the neuroai-lab plugin's folder: two levels above this skill's base directory (it holds `SKILLS.md`, `venues/` and `bin/`). `lab-run` also passes the absolute paths. Follow the conventions in `<plugin root>/SKILLS.md` (standing alone, scope, unattended runs, the json keys). `<lab profile>` is the folder with the lab's `IDENTITY.md` and `STYLE.md`: the one `lab-run` names, else `$NEUROAI_LAB_PROFILE`, else `~/.config/neuroai-lab/profile/`, else `<plugin root>/profile.example/` (a generic stand-in: then say in the report that the identity framing is generic).

Works at any stage: before there are results, score what exists and say which scores are not yet meaningful. A scoped request (claim or hypothesis ids, a section) gets the depth on that scope, but the json stays complete.

Judge the project in the current directory as a demanding senior editor and an honest, friendly PI would. Do not change any project file except the output report (and the `log.md` cost line when not started by `lab-run`).

The report is read by people and by lab tools: dashboards parse the JSON block at the end, so it must be complete and exact.

## Inputs (read in this order; stay within budget)
1. `TARGET.md`, `project/CLAIMS.md`, `project/DECISIONS.md`, the last 30 lines of `log.md`, the newest earlier `project/reviews/*_evaluate.md` (to say what changed since), and the newest `*_ideas.md` and `*_reasoning-chain*.md` if any. None of these is required. A chain audit newer than CLAIMS.md tells you which claims follow from their evidence; use its verdicts for "Claims backed by evidence", and say so.
2. The lab identity and style: `<lab profile>/IDENTITY.md` and `<lab profile>/STYLE.md`; the venue cards in `<plugin root>/venues/` for any venue you rank that has one.
3. Repo survey: Glob the tree. Read `README*`, the paper's main `.tex`/`.md` (abstract, section headings, figure captions, discussion), the file names in `results/` and `figures/`, the key result summaries (JSON, CSV, markdown and logs under 200 KB) that back each claim in CLAIMS.md, and the entry points in `code/`. Do **not** read `data/` contents or files over 200 KB; names and sizes are enough.

If `TARGET.md` is missing or still a blank template, say so and evaluate against an inferred target, marked *(inferred)*.

## Computed checks (facts, not opinions)
- Each claim in CLAIMS.md has an evidence path, and that path exists (Glob it).
- Each planned figure in TARGET has a file in `figures/` and an entry point in `code/`.
- Days since the last `log.md` entry and since the last modified file in `code/` or `results/`.
- Leftovers in the paper: `??`, `TODO`, `Blabla`, `[citation needed]`, placeholder authors, stale affiliations.
- Hypotheses: count by status (open, supported, rejected).
- Chains, when CLAIMS.md has a `## Chains` section (format in `<plugin root>/skills/reasoning-chain/SKILL.md`): every hypothesis in TARGET §3 has a branch; every claim id cited in a chain exists; every claim is cited by some chain; each `Now:` line agrees with the status of the claims it cites and with the hypothesis's status in TARGET §3. List each mismatch. A project with no Chains section: say so in one line and skip the rest.

## Judgements
1. **Relevance of every claim and hypothesis to the paper target.** For EVERY claim id in CLAIMS.md and every hypothesis id in TARGET.md: a score 0-100 for how much it matters to the paper TARGET.md describes (question, headline framing, dream abstract, venue), a role and a one-line reason. 90-100 `headline` (the result the paper stands on); 65-89 `core` (the main text needs it); 35-64 `supporting` (supplement, controls, robustness); 0-34 `peripheral` (off-target). Do not skip ids.
2. **Completion** 0-100 (distance to a paper submitted at the target venue) and a **stage**: idea / exploring / results / drafting / submitted / revision, plus a few words.
3. **Readiness to submit now** 0-100, a one-line verdict, blockers (most serious first, at most 6) and the time to submission at the current pace.
4. **Core scores (1-5, the lab's five; the board reads these names exactly):** Hypotheses resolved; Claims backed by evidence; Venue readiness; Reproducibility; Identity and style fit (signature moves of IDENTITY.md and the STYLE checklist, Part D).
5. **Extended metrics (0-10, one-line note each), exactly these names:** Novelty; Significance; Strength of evidence; Rigor and controls; Theory–data link; Reproducibility; Manuscript completeness; Clarity of the story; Hypotheses resolved; Momentum; Risk (10 = low risk).
6. **Venues: the ten best-fitting journals or conferences**, best fit first, ranked honestly (the TARGET venue need not be first). For each: fit 0-100, realistic acceptance chance in percent once the blockers are fixed, why it fits, what it would need. Mark which one is the TARGET venue and which is the reach (one tier up) and the safe option.
7. **Strengths** (up to 5) and **gaps** (up to 6) between now and TARGET.

Scores must be justified by what you read, never by what the project hopes for.

## Output
Write `project/reviews/<YYYY-MM-DD>_evaluate.md` with these sections, then stop:
1. Verdict, one paragraph (and what changed since the previous evaluation, if any).
2. Computed checks, as a table.
3. Core scores and extended metrics, as tables.
4. Readiness: score, verdict, blockers, time to submission.
5. Venues: the ten, as a table.
6. Claims and hypotheses: relevance table (id, role, score, reason).
7. Strengths, gaps, and near-term next steps (ambitious directions belong to the `ideas` skill).
8. **Last thing in the file:** one fenced ```json block, exactly this shape (all keys present):
```
{"completion": 0, "stage": "", "summary": "2-3 sentences",
 "metrics": [{"name": "Hypotheses resolved", "score": 1, "note": ""}, ... the five core names, 1-5],
 "extended_metrics": [{"name": "Novelty", "score": 0, "note": ""}, ... the eleven names, 0-10],
 "readiness": {"score": 0, "verdict": "", "blockers": [""], "time_to_submission": ""},
 "target_venue": "", "journals": [{"name": "", "fit": 0, "chance": 0, "why": "", "needs": "", "tag": "target|reach|safe|"}],
 "claims": [{"id": "C1", "relevance": 0, "role": "core", "why": ""}],
 "hypotheses": [{"id": "H1", "relevance": 0, "role": "core", "why": ""}],
 "strengths": [""], "gaps": [""], "remaining": [""],
 "next_steps": [{"step": "", "why": "", "effort": "S|M|L"}],
 "scope": "", "based_on": [""], "suggested_next": [{"skill": "", "scope": "", "why": ""}]}
```
`remaining` is at most 4 short items; `next_steps` at most 5 near-term fixes. `scope`, `based_on` and `suggested_next` are as in `SKILLS.md`.

## Cost line
If you were **not** started by `lab-run` (the runner appends the exact line itself), append one line to `log.md`:
`- <YYYY-MM-DD HH:MM> | evaluate | <model> | tokens ≈ <estimate> | cost ≈ unknown (interactive; see /cost) | project/reviews/<file>`

Write plainly.
