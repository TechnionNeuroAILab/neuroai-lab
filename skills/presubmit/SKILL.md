---
name: presubmit
description: Pre-submission check of a Neuro-AI lab manuscript against the lab STYLE.md checklist, TARGET.md and CLAIMS.md - finds leftovers, unsupported claims, hedging problems, term drift and figure/claim mismatches. Use before sending a paper, preprint, grant or abstract out.
---

# presubmit

> `<plugin root>` is the neuroai-lab plugin's folder: two levels above this skill's base directory (it holds `bin/`). `lab-run` also passes the absolute paths. `<lab profile>` is the folder with the lab's `IDENTITY.md` and `STYLE.md`: the one `lab-run` names, else `$NEUROAI_LAB_PROFILE`, else `~/.config/neuroai-lab/profile/`, else `<plugin root>/profile.example/` (a generic stand-in: then say in the report that the identity framing is generic).

Check the manuscript in this project and report problems. **Do not edit the manuscript.** Write only the report.

## Find the manuscript
- Look for the main `.tex` file: the one with `\documentclass`, under `paper*/`, `overleaf*/` or the repo root. If several exist, take the most recently modified and name the others in the report. A PDF only, or a Google Doc export, is also fine.
- Also read `TARGET.md` (the venue and claims it promises), `project/CLAIMS.md` (evidence and frozen terms), and `<lab profile>/STYLE.md` (Parts B-D).

## Checks (each finding: location `file:line` or section, quote, and the fix)
1. **Leftovers:** `??`, `TODO`, `XXX`, `Blabla`, `[citation needed]`, `\textcolor{red}`, `\todo`, author comments (`[E:`, `% Name:`), placeholder authors or affiliations, figure captions copied from another paper, "Lorem", empty sections, undefined `\ref` or `\cite` (check the `.log`/`.aux` if present).
2. **Claims vs evidence:** every claim in the abstract and in results headings has a row in CLAIMS.md with status `solid`. Flag claims that are `preliminary`, `weakened` or missing. When CLAIMS.md has a Chains section, also check each conclusion in the abstract and discussion against its branch: it may say no more than the `If` line the branch's `Now:` line names. Flag a conclusion drawn from a branch with no answer yet.
3. **TARGET fit:** does the paper answer the TARGET question, at the size the venue needs? Are the hypotheses' competing alternatives addressed?
4. **Abstract template** (STYLE Part B): gap, "Here we", findings, mechanism, "Thus". The claim size must match the evidence.
5. **Hedging:** stacked hedges ("appeared to possibly"); more than one of "Interestingly/Remarkably/Strikingly"; unsupported "novel / first / to the best of our knowledge"; "we show" used for correlational evidence.
6. **Term drift:** a term frozen in CLAIMS.md (or defined in the paper) used under another name later; metric names that change between sections.
7. **Figures:** every figure is referenced in order; every planned TARGET figure exists; captions list n and the test; nothing is mentioned in the text but missing from the figures.
8. **"What we do and do not claim" and limitations** are present, with predictions stated.
9. **Venue mechanics** (only if the venue is known): word or page limits, abstract length, required sections (Significance, Teaser, Author summary, checklist), anonymisation for double-blind venues.

## Output
Write `project/reviews/<YYYY-MM-DD>_presubmit.md`:
1. **Verdict:** ready / ready after fixes / not ready, plus the 3 blocking issues.
2. **Findings table:** severity (block / fix / polish), check number, location, quote, fix.
3. **STYLE Part D checklist** with ✔ / ✘ per item.

Be literal and precise: quote the text, give the location. Never rewrite the paper in the report beyond one-line suggested fixes.

## Cost line
If not started by `lab-run`, append to `log.md`:
`- <YYYY-MM-DD HH:MM> | presubmit | <model> | tokens ≈ <estimate> | cost ≈ unknown (interactive; see /cost) | project/reviews/<file>`
