---
name: targets
description: Propose new paper targets for the Neuro-AI lab, each a question with hypotheses, falsifiers and competing hypotheses in TARGET.md format, by looking across the lab's projects (or within the ones named). Sources are solid results that fall outside their own paper, alternative papers seen by ideas reports, links between projects, and gaps in the lab identity. Use when asked for new projects, new targets, new papers or spin-offs, what the lab should start next, or connections between projects.
---

# targets

> `<plugin root>` is the neuroai-lab plugin's folder: two levels above this skill's base directory (it holds `SKILLS.md`, `venues/` and `bin/`). `lab-run` passes the absolute paths, the projects to read, the monitor's summaries if there are any, the project template, and the folder to write in. Follow the conventions in `<plugin root>/SKILLS.md`. `<lab profile>` is the folder with the lab's `IDENTITY.md` and `STYLE.md`: the one `lab-run` names, else `$NEUROAI_LAB_PROFILE`, else `~/.config/neuroai-lab/profile/`, else `<plugin root>/profile.example/` (a generic stand-in: then say in the report that the identity framing is generic).

Goal: the next papers the lab should start. `ideas` makes one project's paper better. This skill looks for papers that
no project is writing yet. It reads many projects briefly and never one in depth.

**Proposals only.** Never change a project. Write only in the targets folder. In a conversation, write where the
person says. If they don't say, propose `<plugin root>/../targets/` and ask, but not when the plugin folder sits
directly in the home folder.

## Scope
- **No scope:** every project `lab-run` lists. In a conversation: every folder under `~/projects` that has a
  `TARGET.md`.
- **Project folders named:** seeds come only from those. With one project, these are its spin-offs. Other projects
  are read only to check for links and overlap.
- **A theme or a question:** targets on that theme.

## Read (briefly and widely; stay within budget)
1. **For each project, its summary first.**
   - The monitor's `<summaries>/<folder>.json`, when `lab-run` names that folder. It holds the summary, the stage,
     every claim and hypothesis with its relevance and role, the gaps, and the newest ideas: new claims, TARGET
     edits with any alternative paper, and dreams.
   - Otherwise, the json blocks at the end of the project's newest `project/reviews/*_evaluate.md` and
     `*_ideas.md`.
2. **For each project:** `TARGET.md` §1 (question), §3 (hypotheses) and §5 (venue), and the `project/CLAIMS.md`
   table (id, claim, status). Nothing else by default.
3. `<lab profile>/IDENTITY.md` (pillars, signature moves, gaps, venues) and `<lab profile>/STYLE.md` (Part A).
4. Earlier `*_targets*.md` reports in the targets folder, so you do not propose again a target the PI has seen. If
   you deliberately do, say "repeated from <date>".
5. **Deeper reads only to check the result a new target stands on:** the evidence file a seed claim cites, at most
   about 10 files, each under 200 KB. Do not read whole codebases. Never read `data/`.
6. **Web searches:** up to 8, to check that each target is not already published and to find the closest work.

## Where new targets come from
- **Results that outgrow their paper:** claims that are `solid` or `preliminary` but that `evaluate` rated
  `peripheral` or `supporting`. They are good results that sit off their own paper's target.
- **Papers `ideas` already saw:** an `alternative` in its TARGET edits, or a dream that leaves the project's target.
- **Bridges:** projects that share a method, a model, a dataset or a question, where together they answer what
  neither can alone.
- **Gaps:** a gap named in `IDENTITY.md` that existing results could start to fill.
- **Negative results:** a refuted claim that points to a different question.

Each target stands on something the lab already has: a result, a dataset, a model or a method. Say what it is, or
mark the target *(new start)*.

## Each target
Write it in the project template's `TARGET.md` format, sections 1 to 10 (`lab-run` gives the template's path):
- **§1 Question:** one sentence.
- **§2 Why it matters:** include the closest published work.
- **§3 Hypotheses:** two to four rows, each with the result that would falsify it and its competing hypothesis;
  status `open`.
- **§4 Approach:** the minimal model, the main analysis, the data (which project's files), and the dissociation.
- **§5 to §10:** the venue and a fallback, the dream abstract (STYLE.md template), two to four planned figures, the
  non-goals, the kill criterion and the identity fit.

Outside the TARGET text, give:
- the source projects and the files the target stands on;
- the first step that takes about a week, with what result counts as "go";
- the cost and risk (S / M / L).

Be ambitious but honest:
- Never invent results.
- Size each hypothesis to what could be tested.
- Mark speculation *(speculative)*.
- Do not steer toward the identity's periphery topics.

## Output
Propose at most 5 targets, ordered by payoff × probability ÷ cost.

1. **The report:** `<YYYY-MM-DD>_targets.md`, or `_targets_<scope>.md` for a scoped run. It holds:
   - a summary paragraph;
   - a table of the targets: title, kind, source projects, effort, why now;
   - each target in full;
   - the targets you considered and dropped, one line each, with the reason;
   - questions for the PI;
   - last, one fenced json block:
   ```json
   {"summary": "", "scope": "", "based_on": [""],
    "targets": [{"slug": "", "title": "", "kind": "spin-off|bridge|gap|new start", "question": "",
                 "hypotheses": [{"id": "H1", "text": "", "falsifier": "", "competitor": ""}],
                 "sources": [{"project": "", "files": [""]}], "venue": "", "first_step": "",
                 "effort": "S|M|L", "risk": "", "file": "<YYYY-MM-DD>_<slug>.TARGET.md"}],
    "dropped": [{"title": "", "why": ""}],
    "suggested_next": [{"skill": "", "scope": "", "why": ""}]}
   ```
2. **One draft per target:** `<YYYY-MM-DD>_<slug>.TARGET.md`, holding only that target's TARGET.md text, from
   `# TARGET: <title>` through §10. The slug is short and uses lower-case letters, digits and hyphens. The draft is
   ready for `new-project --target`.

## After
The PI picks a target. `<plugin root>/bin/new-project <folder> --target <draft>` creates the project from that draft,
and records it in DECISIONS as a draft for the PI to confirm. Before that, `reasoning-chain` can check the draft's
hypotheses.

## Cost line
If you were not started by `lab-run`, append to `log.md` in the targets folder:
`- <YYYY-MM-DD HH:MM> | targets | <model> | tokens ≈ <estimate> | cost ≈ unknown (interactive; see /cost) | <report file>`
