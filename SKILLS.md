# Using the skills: for people and for orchestrating agents

The skills are tools, not a pipeline. Each one works alone, at any stage of a project, and can be picked up by a
person (`/neuroai-lab:<skill>`, or asked in words) or by an agent (`lab-run <skill>`, or its own skill tool). They
share the project's files, not an order. Pick the one that answers the question you have now.

## Which skill, when

| You want to know | Skill | Useful from | Writes |
| :- | :- | :- | :- |
| Where the project stands against its target; which venues fit | `evaluate` | any stage (scores are thin before results) | `project/reviews/<date>_evaluate.md` |
| What would make the paper better or sooner; whether the target is reachable | `ideas` | any stage (richer with results) | `project/reviews/<date>_ideas.md` |
| Which new papers the lab could start: spin-offs, links between projects, gaps in the identity | `targets` | whenever; across all projects or the ones named | `targets/<date>_targets.md`, plus one `.TARGET.md` draft per target, outside any project |
| Whether a claim, hypothesis or plan follows from its question and evidence; which test would settle a question | `reasoning-chain` | the first question on; claims once there are results | the conversation, or `project/reviews/<date>_reasoning-chain.md`; the Chains section of `project/CLAIMS.md` once the PI applies it |
| The related work, read and verified | `literature` | any stage | `project/literature/` |
| Whether the gap behind each hypothesis is real, and where the hypotheses sit among the literature's (novelty × impact map) | `gap` | once hypotheses exist; again before writing and every few months | `project/reviews/<date>_gap.md`, `project/reviews/gap/<date>/` |
| A figure for each claim that has none | `figure` | results | `project/figures/claims/` |
| A short paper toward the target | `draft` | results | `project/drafts/` |
| How the strongest close papers in the target venue write: model papers, a style profile, model paragraphs by function | `style-corpus` | before drafting or rewriting (both run it themselves) | `project/writing/corpus/<date>/` |
| Whether a manuscript is ready to leave the lab | `presubmit` | drafting | `project/reviews/` |
| TARGET, CLAIMS and DECISIONS for a project that predates the template | `retrofit` | once | the drive files (drafts if they exist) |
| A night of agents on the project's open claims | `swarm` | results or a sharp question | `project/swarm/` |
| What the last results mean for the target, and what to do next | `steer` | any stage; again whenever something happens | `project/steer/` (journal, plan); in mode `decide` also TARGET, CLAIMS and DECISIONS |

Swarm runs are also started, watched and collected outside any skill. The engine's
`scripts/swarm/project_swarm.py` (`candidates`, `plan`, `start`, `status`, `collect`, each with `--json`) is for cron,
an orchestrating agent or a person. It records each run in `project/swarm/<RUN>/` the way the `swarm` skill does,
and its `candidates` reads the `suggested_next` items with skill `swarm` from the reports below. Its `collect` names the
next skills in `suggested_next`.

**Steering.** `steer` is the one skill that chooses between the others. It judges what the last jobs on a project
gave against what each was meant to show, picks the next jobs toward the TARGET, and keeps a journal in
`project/steer/`, so each run continues the last. By hand it only proposes. The engine's `scripts/steer/steerctl.py`
runs it as a loop. It wakes `steer` when something happens on a steered project (a job ends, a swarm run is
collected, someone writes in `project/steer/notes.md`, a report or TARGET/CLAIMS/DECISIONS changes, or a day
passes), and once a day across projects (`steer --all`) to share out the budget. In mode `act` it also runs the
plan, within dollar and swarm-hour caps. In mode `decide`, `steer` may also apply changes to TARGET, CLAIMS and
DECISIONS itself (convention 4). A person sets the mode per project with `steerctl enable`.

They help each other without depending on each other. Some examples: `evaluate`'s relevance scores tell
`reasoning-chain` which claims matter most. A chain audit tells `evaluate` whether the claims are backed. `ideas`
explores, and `reasoning-chain` checks what the PI picks from it before it becomes a claim. `targets` builds on
every project's `evaluate` and `ideas`, and `new-project --target` turns the draft the PI picks into a project.

**The Chains section of `project/CLAIMS.md` is the project's map.** It walks the TARGET question down, step by
step, to one test per hypothesis, and names the claims that answer each test and where the evidence stands now.
`reasoning-chain` writes and audits it. `evaluate` checks the claims and TARGET §3 against it, `ideas` says which
chain each proposal touches, `draft` takes its aims from it, `presubmit` holds the paper's conclusions to its `If`
lines, `retrofit` maps it for an older project, and the swarm's charters point at its open tests. Every skill reads
it when it is there and works without it. Its format is in `skills/reasoning-chain/SKILL.md`.

## Conventions (`evaluate`, `ideas`, `reasoning-chain`, `targets`, `steer`)

1. **Stand alone.** When another skill's newest report in `project/reviews/` is newer than the project files it
   judged, use it instead of redoing its work, and name it in `based_on`. Never require one, and never start another
   skill yourself.
2. **Scope.** A request may name a scope: claim or hypothesis ids, a TARGET section, a file or a question. Work on
   that, and say so at the top of the report. A scoped run writes `<date>_<skill>_<scope>.md`, where the scope is a
   short slug such as `C12` or `H2-H3`. That way it never replaces the project's full report, which the research
   monitor reads. With no scope, the run covers the whole project.
3. **Unattended or with a person.** If you were started by `lab-run` or by another agent, nobody can answer, so ask
   nothing; put questions for the PI at the end of the report. With a person, ask only when the scope cannot be
   guessed; otherwise go ahead and say what you assumed.
4. **Proposals only.** No skill changes `TARGET.md`, `project/CLAIMS.md` or `project/DECISIONS.md`, unless the PI
   tells it in the conversation to apply named proposals, or the project is steered in mode `decide` (`steer` only,
   which then writes `steer (agent)` as who decided). Then copy the three files into
   `project/reviews/.pre-edit_<date>/`, apply exactly those proposals, and add one DECISIONS row for each. Nothing
   is deleted: a claim that goes is given a status that says why. The Chains section of CLAIMS.md follows the same
   rule. Its steps, tests and `If` lines are the project's approach, so a change to one takes a DECISIONS row that
   names the steps (`T.2`, `H1.4`). Its `Answered by:` and `Now:` lines follow the claims table: when a claim
   changes, update them in the same edit, with no row of their own.
5. **A machine-readable end.** The report ends with one fenced json block, in the shape the skill gives. Every shape
   also has these keys:
   - `"scope"`: `""` for the whole project;
   - `"based_on"`: the other reports and key files used, with their dates;
   - `"suggested_next"`: at most 3 items, `{"skill": "", "scope": "", "why": ""}`, and only where another skill
     would clearly help. A suggestion for whoever orchestrates, never a step to run.
6. **Exploring and checking are separate.** `ideas` may go beyond the current hypotheses and chains.
   `reasoning-chain` checks what the project claims, not what it may explore.
