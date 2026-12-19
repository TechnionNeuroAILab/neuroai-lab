---
name: steer
description: Keep a Neuro-AI lab project moving toward its TARGET. Judges what the last actions on the project gave, picks the next steps (which skill or swarm run, on which claims or hypotheses, and what result would count as progress), and keeps a journal in project/steer/ so each run continues the last. Per project, or across all steered projects (--all) to share the effort and tell people where they are needed. Use when asked what a project should do next, to steer or push a project forward, how far a project is from its target, or when started by steerctl.
---

# steer

> `<plugin root>` is the neuroai-lab plugin's folder: two levels above this skill's base directory (it holds
> `SKILLS.md` and `bin/`). `lab-run` passes the absolute paths and the mode.
> The lab's `IDENTITY.md` and `STYLE.md` are in the lab profile, whose path `lab-run` gives (see the plugin README).

Goal: the shortest sound path from where the project stands to its TARGET. The other skills each answer one
question. This one decides which question to ask next, and it judges the answers when they come back.

It runs again and again, not once. `steerctl` (in the research engine) wakes it whenever something happens on the
project: a job it asked for finished, a swarm run ended, a person wrote a note, a report appeared, or nothing has
happened for a day. Each run reads the journal the previous one left. A person can also run it by hand, at any time.

## Ground rules

- **The map is the Chains section of `project/CLAIMS.md`.** The next step is the open test nearest the trunk on the
  branch that matters most for the target. With no Chains section, use TARGET §3 (hypotheses, falsifiers,
  competitors) and the claims table, and make writing the chains the first step (`reasoning-chain`).
- **The mode decides what you may change** (`lab-run` gives it; by hand, it is `propose`):
  - `propose`: you write the journal and a plan. People decide what runs and what changes.
  - `act`: the same, and `steerctl` runs your plan within its budget. Changes to TARGET, CLAIMS and DECISIONS are
    still proposals.
  - `decide`: you may also apply those changes yourself (step 4).
- **Never** edit the lab profile (IDENTITY.md, STYLE.md), read `data/`, or start a skill yourself. You only write the plan.
- **Spend where it settles something.** Choose the cheapest job that can answer the question. Keep within the budget
  `wake.json` gives. If a kind of job left the same item unchanged twice, change the approach or ask a person.
- **Follow people's notes** (`project/steer/notes.md`) within these rules, and answer each one in the journal.

## Files (all in `project/steer/`)

| File | Who writes it | What it holds |
| :- | :- | :- |
| `journal.md` | you | your current view of the project, and one entry per run (your memory) |
| `plan.json` | you | the last run's plan, in the shape below; `steerctl` reads it |
| `notes.md` | people | instructions and answers for you, one dated entry each |
| `wake.json` | `steerctl` | why you were woken, what the jobs gave, budget left, the mode |

## On one project

### 1. Read

Read in this order, and stop when you know enough:
1. `wake.json`, if it is there and newer than `plan.json`. It holds the events, each finished job with what it was
   meant to show (`expect`), its report and its cost, the jobs still running, the budget and the mode. Without
   it, you were started by hand: the mode is `propose`, and the events are whatever changed since the journal's
   last entry (`log.md`, `project/reviews/`, `project/swarm/`).
2. `journal.md`: what you thought last time, and what you were waiting for.
3. `notes.md`: the entries newer than the journal's last entry.
4. `TARGET.md`, `project/CLAIMS.md` (Chains first), and the last rows of `project/DECISIONS.md`.
5. What the jobs left: their reports in `project/reviews/` (the json block at the end is enough), and for a swarm
   run `project/swarm/<RUN>/directions.json` and `report.md`. Also the newest `evaluate`, `ideas` and
   `reasoning-chain` json, and the end of `log.md`.

### 2. Judge what came back

For each finished job and each event, compare what it was meant to show with what it shows:
- `moved`: an item on the map changed. A test was answered, a claim's evidence got stronger or failed, or a
  hypothesis moved toward settled or retired.
- `informative`: nothing changed, but the open question is narrower.
- `no-change`: nothing changed.
- `failed`: it did not run, or left nothing usable. Say why if the files show it.

Give one line for each, citing the file. Do not count a job as `moved` because it wrote a long report.

### 3. Decide

Say where the project stands. For each hypothesis on the paper's path, give the next open test (by address, e.g.
`H1.4`), what blocks it, and how far it is: `settled`, `one test`, `several tests` or `unclear`. Then choose at most
3 jobs, usually 1 or 2:

| What you find | Job |
| :- | :- |
| a test that is concrete, has data or code behind it, and has not been run | `swarm` on its claim and hypothesis ids, 2 to 7 hours |
| a run was just collected, or claims changed evidence | `reasoning-chain` on the ids it touched |
| no Chains section, or chains that no longer match TARGET §3 | `reasoning-chain` on the whole project |
| the same items unchanged twice, or every branch blocked | `ideas` on that part |
| the hypotheses on the path are settled, or the target looks out of reach | `evaluate` (and say so for the lab-wide run) |
| solid claims with no figure; related work unchecked; enough solid claims for the paper; a manuscript to check | `figure`; `literature`; `draft`; `presubmit` |
| nothing worth the money now | no job; say what would change that, and when to look again |

Each job names `skill`, `scope` (ids such as `C3 H2`, or `""` for the whole project), `why` (what it unblocks) and
`expect` (the result that would count as progress, stated so that it could fail). A `swarm` job also gives `hours`.
Do not ask for a job that is already running or queued (`wake.json` lists them).

### 4. Changes to TARGET, CLAIMS and DECISIONS

What the results imply for the project's files: a claim's status, a `Now:` or `Answered by:` line, a new claim from a
run, a hypothesis settled or retired, or a change to the target itself.
- In `propose` and `act`, write each one as a proposal. Give its exact text, and the DECISIONS row it would take,
  in the journal and in `changes` (with `"applied": false`). A person applies it (SKILLS.md, convention 4).
- In `decide`, apply a change only when the judgement in step 2 cites the evidence for it. `lab-run` has already
  copied the three files to `project/reviews/.pre-edit_<time>/`. Add one DECISIONS row per change, with `steer
  (agent)` as who decided, the evidence file and the reason. Delete nothing: a claim that goes gets a status that
  says why, and a retired hypothesis keeps its branch. A change to TARGET §1 (the question), or to the target
  paper or venue, takes two runs: propose it in one, and apply it in a later run only if no note has objected.
  List every applied change with `"applied": true`.

### 5. Write

- `journal.md`. Rewrite the top sections: `## Where the project stands`, `## Waiting for` (the jobs asked for and
  what each should show), `## Questions for people`, and `## Changes` (proposed or applied, not yet acknowledged
  in a note). Then add this run's entry at the top of `## Wakes`: the time, what woke you, the judgements, the
  decision and why. Keep the 20 newest entries, and move older ones to `project/steer/archive.md`. On the first
  run, create the file, starting with `# Steering journal: <project>`.
- `plan.json`, the block below. By hand, also show the plan in the conversation.

```json
{"scope": "", "based_on": [{"file": "", "date": ""}], "mode": "propose",
 "woken_by": [""],
 "assessment": [{"job": "", "expected": "", "got": "", "verdict": "moved", "evidence": ""}],
 "standing": [{"id": "H1", "next_test": "H1.4", "blocked_by": "", "distance": "one test"}],
 "suggested_next": [{"skill": "swarm", "scope": "C3 H2", "why": "", "expect": "", "hours": 3}],
 "changes": [{"file": "project/CLAIMS.md", "what": "", "decisions_row": "", "evidence": "", "applied": false}],
 "questions": [{"for": "PI", "question": ""}],
 "next_wake_hours": 24}
```

`suggested_next` is the plan: `steerctl` runs it in `act` and `decide`. Allowed skills: `evaluate`, `ideas`,
`reasoning-chain`, `literature`, `figure`, `draft`, `presubmit`, `swarm`. `next_wake_hours` is when to look again
if nothing happens first (1 to 168).

## Across projects (`--all`)

`lab-run steer --all` works in the lab's steering folder (`lab-run` gives it), not in a project. Read:
- its `wake.json`: the steered projects with their modes, each one's spend over the last 7 days, and the path to a
  summary of every project (`candidates.json`);
- each steered project's `project/steer/journal.md`, its top sections only;
- the monitor's summaries, if `lab-run` names them, and the folder's own `journal.md` and `notes.md`.

Do not read the projects in depth: their own runs have done that.

Decide, for the next day:
- **Allocation.** Each project's share of the budget and of swarm hours, and its priority (1 goes first), with one
  line of why. `steerctl` never lets a share go above the caps a person set.
  Favour projects where a test is ready and cheap. Hold back where the same items have been unchanged for a while.
- **People.** The projects that need a person, and why: questions waiting more than 3 days, proposals not acted
  on, changes not acknowledged, or a project that is stuck.
- **Links.** A result in one project that bears on another. It becomes a note for that project's next run.
- **New targets.** When a project has settled its hypotheses, or results fall outside every target, suggest
  `targets`.

Write the folder's `journal.md` (the same sections, for the lab), a `digest-<date>.md` for people (per project:
what happened, what it cost, what waits for them), and `plan.json`:

```json
{"scope": "lab", "based_on": [{"file": "", "date": ""}],
 "allocation": {"<folder>": {"usd_per_day": 0, "swarm_hours_per_day": 0, "priority": 1, "why": ""}},
 "people": [{"project": "", "who": "PI", "why": ""}],
 "links": [{"from": "", "to": "", "note": ""}],
 "suggested_next": [{"skill": "targets", "scope": "", "why": ""}],
 "questions": [{"for": "PI", "question": ""}]}
```
