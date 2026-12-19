---
name: retrofit
description: Bring an existing Neuro-AI lab project onto the lab template by drafting TARGET.md, project/CLAIMS.md and project/DECISIONS.md from what is already in the folder, for the PI to confirm. Use when asked to retrofit, migrate or set up the template in an existing project.
---

# retrofit

> `<plugin root>` is the neuroai-lab plugin's folder: two levels above this skill's base directory (it holds `bin/`). `lab-run` also passes the absolute paths. `<lab profile>` is the folder with the lab's `IDENTITY.md` and `STYLE.md`: the one `lab-run` names, else `$NEUROAI_LAB_PROFILE`, else `~/.config/neuroai-lab/profile/`, else `<plugin root>/profile.example/` (a generic stand-in: then say in the report that the identity framing is generic).

Draft the drive files of an existing project from its contents. **Propose; never overwrite.**

## Rules
- Never move, rename or delete existing files.
- Never touch `data/`.
- No git operations.
- If `TARGET.md`, `project/CLAIMS.md` or `project/DECISIONS.md` already exist, write `*.retrofit-draft.md` next to them instead.
- Everything not stated in the sources is marked *(inferred)*. Never invent results, numbers or venues.

## Read
- `README*`, `AGENTS.md` and `CLAUDE.md`, `context/`, and `log.md`.
- The paper's main `.tex` or PDF: abstract, introduction, results headings, figure captions, discussion.
- The file lists of `results/` and `figures/`, and the entry points in `code/`.
- The recent git history of the project and of nested repos, which lab-run puts in the prompt. Use the commit dates for DECISIONS rows.
- `<lab profile>/IDENTITY.md`.

## Write
1. **`TARGET.md`**, from the template at `<project template>/TARGET.md` (lab-run gives the path; otherwise the `template/` folder of https://github.com/TechnionNeuroAILab/project_template, where TARGET.md is `TARGET.md.jinja`). Keep its 10 sections, their numbering and their tables exactly; fill them in. Do the same for CLAIMS.md and DECISIONS.md from `<template>/project/`, and for a new `AGENTS.md` from `<template>/AGENTS.md`.
   - Fill each section from the sources, with the evidence in brackets, e.g. "[abstract, main.tex]".
   - Venue: as stated in the paper or template (class file, e.g. `biorxiv.cls`, `neurips_2026.sty`); otherwise "infer".
   - The dream abstract is the current abstract, tightened to the STYLE template. Mark it as such.
   - The kill criterion and non-goals are usually missing: propose them, marked *(inferred)*.
2. **`project/CLAIMS.md`.**
   - One row per result-section claim or figure.
   - Link evidence paths that exist. Set status from what the results show: preliminary if a single run, solid only with replication or controls visible.
   - Freeze the terms used in the paper.
   - Fill the Chains section above the claims table by mapping the paper's argument, as the reasoning-chain skill's "Mapping an existing argument" says (`<plugin root>/skills/reasoning-chain/SKILL.md`, format under "The Chains section"). Write a trunk, then one branch per hypothesis you wrote in TARGET §3. Take each step from the sources, and write `Why: none given.` where they give no reason.
3. **`project/DECISIONS.md`.**
   - Reconstruct major past pivots from `log.md`, git history and previous versions, marked *(inferred)*.
   - Add a final row: "retrofitted to the lab template".
4. **Missing folders:** create `project/reviews/`, plus `log.md` if absent.
   - Do not restructure an existing layout. Map it instead: add a "Folder map" note to the end of `AGENTS.md` (or create one from the template) saying where code, results and figures actually live.
5. **Questions for the PI:** append to `log.md` a short list of up to 6 one-line questions that only the PI can answer. Typically: venue, the H1 phrasing, non-goals, kill criterion, authorship.

## Cost line
If not started by `lab-run`, append to `log.md`:
`- <YYYY-MM-DD HH:MM> | retrofit | <model> | tokens ≈ <estimate> | cost ≈ unknown (interactive; see /cost) | TARGET.md, project/`
