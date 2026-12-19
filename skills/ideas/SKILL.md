---
name: ideas
description: From a Neuro-AI lab project's current state (and its newest evaluation or chain audit, if any), propose new claims, hypothesis changes and additions, TARGET edits (up to a different paper when the results support one), three ambitious directions, and a verdict on whether the target is within reach. Use when asked for ideas, next steps, directions, how to make a project stronger or whether its target is still realistic.
---

# ideas

> `<plugin root>` is the neuroai-lab plugin's folder: two levels above this skill's base directory (it holds `SKILLS.md`, `venues/` and `bin/`). `lab-run` also passes the absolute paths. Follow the conventions in `<plugin root>/SKILLS.md` (standing alone, scope, unattended runs, the json keys). `<lab profile>` is the folder with the lab's `IDENTITY.md` and `STYLE.md`: the one `lab-run` names, else `$NEUROAI_LAB_PROFILE`, else `~/.config/neuroai-lab/profile/`, else `<plugin root>/profile.example/` (a generic stand-in: then say in the report that the identity framing is generic).

This is the lab's exploring skill. Works at any stage: with no results yet, the claims sections may be short, and the directions carry the report. A scoped request (a hypothesis, a claim, a TARGET section) gets ideas for that part only.

Goal: push the project to a **better paper, sooner**. Every proposal should either raise the paper's value or shorten the path to submitting it at its target, and you must say honestly whether that target is reachable at all.

**Proposals only.** Do not change TARGET.md, CLAIMS.md, DECISIONS.md or any other project file: the PI decides. Write only the output report (and the `log.md` cost line when not started by `lab-run`).

## Read (the results matter; stay within budget)
1. `TARGET.md`, `project/CLAIMS.md`, `project/DECISIONS.md`, the last 40 lines of `log.md`.
2. **Other skills' newest reports, if any; none is required.**
   - `project/reviews/*_evaluate.md` (readiness, blockers, gaps, venues, claim relevance): use it rather than redo it, and say if it is older than the last results.
   - `*_reasoning-chain*.md` (which claims follow from their evidence): do not propose again a claim it found unbacked, unless you bring new evidence.

   Without them, work from the repo.
3. Earlier `*_ideas.md` / `*_next-steps.md` reports, so you do not repeat a proposal the PI already saw (say "repeated from <date>" if you deliberately do).
4. `<lab profile>/IDENTITY.md` (pillars, signature moves, gaps) and `<lab profile>/STYLE.md` (Part A).
5. **The repo and the results:** Glob the tree; read the paper's abstract, results headings, figure captions and discussion; the summaries in `results/` (JSON, CSV, markdown, logs under 200 KB; heads of larger ones); the main analysis and model entry points in `code/`, enough to know what was really computed, at what scale and with which controls. Swarm or agent outputs inside the project (e.g. `research/`, `results/*swarm*`) count as results. Never open `data/` contents.
6. Web searches: up to 8, to check novelty of new claims and directions and to find the closest competing work (cite it).

Survey wide, then read deep where it matters (about 30 files fully at most).

## Think
- What do the results **actually** show, including findings nobody has written up yet (results files with no claim in CLAIMS.md, negative results that sharpen a claim, robust side findings)?
- Which claims are weaker than CLAIMS.md says, and which are stronger?
- Do the hypotheses still match the evidence? Which one should be split, sharpened, added or retired? Do not limit yourself to the current hypotheses or chains: a better question is a valid proposal.
- Is the TARGET paper still the best paper these results can make? Only in the extreme case, when the collected results clearly support a different and better (or more reachable) paper, propose a re-targeting, and show the evidence.
- What is the shortest path from here to submission at the target venue? What is the one result that would make the paper undeniable?
- Which lab pillar does it sit on, and which IDENTITY gap could it fill? Any connection to another lab project?

## Output
Write `project/reviews/<YYYY-MM-DD>_ideas.md` with these sections, then stop:
1. **Reach verdict** (first, one paragraph): is the TARGET (paper + venue) within reach with more work, within reach only with major new work, or out of reach? Probability of submitting at the target venue by the TARGET date (or within 6 months if none), what it takes, and the main risk.
2. **New claims** the results already support or nearly support: claim text sized to the evidence, which hypothesis it serves (when CLAIMS.md has a Chains section: which branch's test it answers or which step it supports, or that it needs a new branch), the evidence paths, the status it would have in CLAIMS.md, why it improves the paper, and what would secure it.
3. **Changes to existing claims**: strengthen, restate, demote or drop, with the reason (cite results).
4. **Hypotheses**: add, revise, split, merge or retire, each with its falsifying result and competing hypothesis (TARGET.md table format). When CLAIMS.md has a Chains section, name the steps each change touches (`T.2`, `H1.4`). Leave writing the new or changed branch to `reasoning-chain`, and name it in `suggested_next`.
5. **TARGET edits**: `none`, `minor` (wording, venue, figures, dream abstract), `reframe` (same results, new headline), or `new paper` (extreme case). For each edit: the section, the current text, the proposed text, the reason. For `reframe` or `new paper`, also the alternative title, headline claim, venue, why it beats the current target, and its hypotheses (TARGET.md table format: hypothesis, falsifying result, competing hypothesis). A paper the results could make *beside* this one, not instead of it, is not a TARGET edit: name `targets` in `suggested_next`, with this project as its scope.
6. **Three dreams**: ambitious directions (title stated as the claim, the dream, grounding paths, identity, first one-week step with a "go" criterion, cost and risk S/M/L, what would kill it). Order by payoff × probability ÷ cost.
7. **Priority list**: the next 3-6 actions, in order, that move the project fastest toward submission at its (current or proposed) target.
8. **Last thing in the file:** one fenced ```json block, exactly this shape (all keys present):
```
{"summary": "2-3 sentences",
 "reach": {"verdict": "within reach|major work|out of reach", "probability": 45, "by": "date or horizon",
           "what_it_takes": "", "main_risk": ""},
 "new_claims": [{"claim": "", "hypothesis": "H1", "evidence": [""], "status": "solid|preliminary|idea", "why": "", "secure_by": ""}],
 "claim_changes": [{"id": "C1", "action": "strengthen|restate|demote|drop", "proposal": "", "why": ""}],
 "hypothesis_changes": [{"id": "H1 or new", "action": "add|revise|split|merge|retire", "text": "", "falsifier": "", "why": ""}],
 "target_edits": {"level": "none|minor|reframe|new paper",
                  "edits": [{"section": "", "current": "", "proposed": "", "why": ""}],
                  "alternative": {"title": "", "headline": "", "venue": "", "why": "",
                                  "hypotheses": [{"id": "H1", "text": "", "falsifier": "", "competitor": ""}]}},
 "dreams": [{"title": "", "dream": "", "first_step": "", "effort": "S|M|L", "kill": ""}],
 "priority": [""],
 "scope": "", "based_on": [""], "suggested_next": [{"skill": "", "scope": "", "why": ""}]}
```
`probability` is a percentage 0-100 (45, not 0.45). `scope`, `based_on` and `suggested_next` are as in `SKILLS.md`. Use `"alternative": null` unless the level is `reframe` or `new paper`.

Ambitious but honest: never invent results; mark speculation *(speculative)*; size every proposed claim to its evidence; do not steer toward the identity's periphery topics. State scope positively, never as "we do not claim" lists.

## Cost line
If not started by `lab-run`, append to `log.md`:
`- <YYYY-MM-DD HH:MM> | ideas | <model> | tokens ≈ <estimate> | cost ≈ unknown (interactive; see /cost) | project/reviews/<file>`
