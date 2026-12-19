---
name: rewrite
description: Rewrite a Neuro-AI lab manuscript for its target venue so that it reads like the strongest papers there - builds (or reuses) a style corpus of the 30 closest open-access papers and keeps the 10 best as models, plans the argument and the gaps an outside reader would hit, rewrites every paragraph from exemplars of its function on the strong model, then runs critique cycles in which four blind readers (outside scientist, venue referee, editor, stylist) read the whole paper and the paragraphs they flag are revised - with fidelity checks so no number, citation, reference, equation or claim changes. Use when asked to rewrite, polish, improve the writing of, or restructure a paper for a venue.
---

# rewrite (v2, 17 Dec 2026)

> `<plugin root>` is the neuroai-lab plugin's folder: two levels above this skill's base directory (it holds `bin/`).

Run it with the orchestrator, not inside a chat: each pass is a separate agent with its own model and budget.

```bash
<plugin root>/bin/lab-rewrite <project_dir> --manuscript <path/to/main.tex> --venue plos_cb          # corpus + plan only (checkpoint)
<plugin root>/bin/lab-rewrite <project_dir> --manuscript <...> --venue plos_cb --run                # everything
```

## Options
- `--corpus DIR` / `--no-corpus`: the style corpus to use (default: the newest one for this venue in `project/writing/corpus/`, built with `lab-corpus` when there is none; see the `style-corpus` skill).
- `--cycles N` (default 2): reader-critique and revision cycles.
- `--out DIR`: output folder (default: a dated folder next to the manuscript). Rerunning the same command in the same folder reuses every agent call already saved there, so a crashed run resumes where it stopped.
- `--sections A,S7`: rewrite only these sections (ids as in `plan.md`).
- `--pages N`: page limit of the main text, when it differs from the venue card's.

## Passes
0. **Style corpus** (`lab-corpus`): the 30 closest open-access papers downloaded, the 10 best for writing and venue fit kept; `style_profile.md` and model paragraphs by function (`exemplars.jsonl`).
1. **Plan** (Opus): argument map, where an outside reader would get lost, structural edits, a brief per paragraph (function, point, what to explain, links), soft word budgets (the total may grow up to 10% for explanation unless the venue's page limit is already full). Stops here unless `--run`.
2. **Baseline scores** (one scorer per section): clarity, flow, explanation, voice (against the corpus profile), claims_evidence, hedging (over- and under-claiming), terminology, venue_fit; plus computed indicators (sentence length and spread, connectors, machine-written tells).
3. **Section rewrite** (Opus, one agent per section): each paragraph written from 1-2 exemplars of its function and the style profile, with the section's figures and captions in view.
4. **Checks and repair**: fidelity in code (numbers, citations, references, labels, inline math, \paragraph titles); a copy check (no run of 8 or more words shared with an exemplar); machine-written tells flagged; an independent verifier marks new, stronger, weaker or lost claims as major or minor. Up to two repair rounds; what still has a major problem goes back to the original.
5. **Flow** (Opus): transitions, repetition and term drift across the manuscript; each edit checked again.
6. **Critique cycles** (`--cycles`): four blind readers in parallel (an outside scientist, a venue referee, an editor arguing for acceptance, a stylist with the corpus) each give a reverse outline, the central claim as they understood it, where they got lost, and the main issues. Paragraphs flagged by two or more readers, or with a major issue, are revised (Opus) and checked like any rewrite; a revision that fails keeps the previous text.
7. **Final scores, compile and page check.** Compression only when the compiled main text is over the page limit, and it protects definitions, reasons and the meaning of results.

## Output
`report.md` (words, pages, scores before and after, computed style indicators against the corpus, the reader cycles with each reader's reading of the central claim, repairs and reverts, cost), `compare.html` (original and rewrite side by side per paragraph, with scores and what changed), `main_rewritten.tex`, `plan.md`, `readers_cycle*.json`, and the raw material (`calls/`, `sections_final.json`, `flow_edits.json`, `costs.json`).

## Rules
- The manuscript is never overwritten. Everything goes to a new dated folder next to it.
- Figures, tables, display equations, formal statements and section headings are frozen.
- Scores and readers steer the writing. The hard gates are the fidelity checks, the copy check, a major problem from the verifier, and the page limit.
- The corpus shapes how the paper is written, never what it claims.
- The result is a proposal: the PI reads `compare.html` and decides what goes into the manuscript.
- One cost line per run in the project's log.md (measured 17 Dec 2026: about $8-10 for two sections and one cycle, so roughly $20-40 for a whole paper with two cycles, plus $1-3 for a new corpus).
