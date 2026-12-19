---
name: swarm
description: Plan, launch, watch and harvest a research swarm run (the TechNeuroAI research engine's multi-agent runs) on a Neuro-AI lab project. Use when asked to run the swarm, a swarm run, or swarm research on a project's question, or to check on or collect a swarm run started from this project.
---

# swarm

A swarm run is a set of Claude sessions that work on a question in rounds, until a deadline. Each **group** opens **directions** (one hypothesis each), freezes a contract, runs jobs through a broker, and closes the direction with evidence. A **checker** re-checks every closed direction. A **portfolio** coordinator keeps the board and writes the report.

This skill takes a project's question to a run and brings the results back. The swarm does the research. This skill does not.

**Runs started without this skill.** Cron, an orchestrating agent or a person can also start runs on lab projects with `<root>/current/scripts/swarm/project_swarm.py` (`candidates`, `plan`, `start`, `status`, `collect`, each with `--json`). It records a run in the project the way step 3 does (`project/swarm/<RUN>/run.md`, the charter, a `log.md` line), so steps 4 and 5 apply to its runs too. Its `status <RUN>` gives the numbers for step 4, per project. Its `collect <RUN>` does harvest step 1 and also copies one figure per direction and `directions.json`; steps 2 and 3 (summary, claims draft) stay with this skill.

## Ground rules (never skip)
- **Only on a TechNeuroAI platform server.** Below, `<root>` is `$TECHNEUROAI_ROOT`, by default `/data/techneuroai`. If `<root>/bin/swarmctl` does not exist, stop. Say the swarm runs only on the platform server, and the user can start this skill there or ask the research desk over Remote Control.
- **Call swarmctl by its full path.** Below, `swarmctl` means `<root>/bin/swarmctl` (the TechNeuroAI platform).
- **Ask before anything that spends or changes a run.** Get the user's explicit go-ahead before each of these: `swarmctl new`, `charter`, `launch` and `stop`. Before a launch, say what will run, until when, and that every round uses the user's Claude allowance. Rounds run Claude Fable, at most three sessions at once.
- **Never touch the swarm's internals.** Never edit a run's ledger, job records, broker, or the swarm's clones. Never run the swarm's research scripts yourself. `swarmctl` refuses other members' runs except for `status` and `logs`; leave their runs alone.
- **Respect the project's no-write folders.** Never write to the project's `data/`, `code/`, `results/`, `figures/`, `paper/` or `context/`. Everything this skill writes goes under `project/swarm/`, plus one line in `log.md`.
- **Do not present an unchecked result as a finding.** Each result is either *checked* (with the checker's verdict) or *not checked*.

## 1. Plan (with the user)
1. **Read the project:** `TARGET.md`, `project/CLAIMS.md`, `project/DECISIONS.md`, the last 30 lines of `log.md`, and anything under `project/swarm/` (earlier runs).
2. **Agree four things with the user:**
   - **The question:** one sentence, testable, small enough for the deadline.
   - **The groups:** one to three. Each has a name (lower-case letters, digits and hyphens) and a short id prefix (e.g. `s-`, `dyn-`).
   - **The deadline:** at least **+30 min**. Rounds stop starting 15 minutes before the deadline, so a shorter run does nothing. Use **+45 min** or more if the checker must check the results.
   - **The run name:** 2 to 24 characters, lower-case letters, digits and hyphens, starting with a letter or digit. Default: the project's short name plus a number, e.g. `pvsr-1`.
3. **The project's sources:**
   - The swarm works in its own clone of the engine, not in this repository, so it can only use project files it can read on disk.
   - Find the project's absolute path. Check that the group `techneuroai` can read it (`ls -ld` along the path). Registered projects are linked under `<root>/projects/<NAME>`; other lab sources live under `<root>/store/<NAME>`.
   - If the group techneuroai cannot read it, say so and ask the user how to share it, e.g. by registering the project on the platform or a copy under `<root>/store/`. Do not copy or change permissions yourself.
   - The charter gives that path and says it is **read-only** for the swarm.
4. **GPU work:** say it only if a group needs a GPU. It must ask for `--gpus 1`. On 2026-11-18 broker jobs could not reach the GPU. A fix was committed but had not yet been verified by a run. Suggest a small check direction first.

## 2. Draft the charters
Write one file per group: `project/swarm/<RUN>/charter-<GROUP>.md`. Follow the pattern of `<root>/current/scripts/swarm/charters/smoke.md`:
- **Heading:** `# <Group title> (prefix `<p>-`)`.
- **What the group is for:** one or two sentences, and the project it serves.
- **The question,** and what a good direction looks like: one hypothesis, one test with a statistic and a threshold, a kill criterion, a small budget (jobs, CPU-hours). When `project/CLAIMS.md` has a Chains section, start from its tests: a branch whose `Now:` line has no answer yet, or rests on a `preliminary` claim, is the natural question for a group.
- **What the group may read:** the project's absolute source path, read-only, and which files matter most (paper section, entry points, result summaries). It never opens raw `data/` beyond what a test needs.
- **Its folder:** `research/$ELSC_RUN/<GROUP>/`, with one line per direction in `notes.md`.
- **Limits:** the maximum number of open directions (usually 2 to 4), no subagents unless the user allows them, CPU/GPU limits, and what *not* to study.

The checker and portfolio charters already exist; do not write them.

Show the user every draft, revise until they agree, then wait for the go-ahead.

## 3. Create and launch (each step only after the go-ahead)
```
swarmctl new <RUN>                    # add --test only for a machinery test (shorter waits)
swarmctl charter <RUN> <GROUP> < project/swarm/<RUN>/charter-<GROUP>.md    # once per group
swarmctl launch <RUN> --until "+<N> min" <GROUP> [<GROUP> ...]
```
For a run on lab projects, `<root>/current/scripts/swarm/project_swarm.py plan <FOLDER> [--focus <FOLDER>=C3,H2]` shows the run that `start` would make: charters written from TARGET.md and CLAIMS.md, plus the project's brief. Show it to the user, and run `start` with the same arguments only after the go-ahead. It does the three commands above and the record below.

After about a minute, run `swarmctl status <RUN>`. Roles should be `running`, or have a round in `rounds.log`.
- **If every role is `ended` with no round:** the deadline was too short. Say so; do not relaunch without the go-ahead.

Record the run in `project/swarm/<RUN>/run.md`: the question, groups, deadline, launch time and launch command. Append to `log.md`:
`- <YYYY-MM-DD HH:MM> | swarm | launched <RUN> until <HH:MM>, groups <...> | project/swarm/<RUN>/`

## 4. Watch (when asked)
Read:
- `swarmctl status <RUN>`;
- the board and report: `<root>/swarm/engines/<OWNER>/<RUN>/research/<RUN>/board.md` and `report.md`;
- each group's `notes.md`;
- the end of a role's round log, if needed: `swarmctl logs <RUN> <ROLE>`.

Answer in a few lines, with numbers:
- directions by state;
- jobs (running, completed, failed);
- refusals, errors, usage-limit waits;
- what each group claims, and whether it has been checked.

If a role's rounds keep ending in errors, a broker refusal repeats, or the run waits on usage limits: read the round log and propose a fix, such as a charter change or a stop. Charter changes take effect at the next round; apply them only after the go-ahead.

## 5. Harvest (when the run has ended)
1. **Copy the run's report and board** to `project/swarm/<RUN>/report.md` and `board.md`. Copy the evidence files the closed directions cite into `project/swarm/<RUN>/evidence/` only if they are small (under 1 MB). Otherwise give their paths.
2. **Write `project/swarm/<RUN>/summary.md`.** For each direction, give its id, the hypothesis, the outcome (supported / negative / inconclusive / abandoned), and the number and evidence path. Also give the checker's verdict, or *not checked*.
3. **Write `project/swarm/<RUN>/claims-draft.md`:** candidate entries for `project/CLAIMS.md`, only from **checked** directions, each with its evidence path. When CLAIMS.md has a Chains section, also give for each entry the branch whose test it answers (`H2`) or the step it supports (`T.2`), and the `Now:` line as it would read. Do not edit CLAIMS.md yourself. The PI moves the claims they accept.
4. **Note problems with the machinery** that the report raises (refused jobs, GPU, audit limits) in the summary, under *For the operator*.
5. **Append to `log.md`:** `- <YYYY-MM-DD HH:MM> | swarm | <RUN> ended: <n> directions (<by outcome>), <n> checked | project/swarm/<RUN>/summary.md`
