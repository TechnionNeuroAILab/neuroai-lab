---
name: reasoning-chain
description: Turn a research question into a reasoning chain, a short numbered line of reasoning that narrows the question step by step (each step with its reason) down to a well-defined question that an experiment, simulation, derivation or analysis can answer, and then says what each possible answer would mean for the original question. Use whenever someone wants to reduce, sharpen, operationalise or break down a scientific or research question, decide what study would answer it, lay out the argument of a project, grant or study before work starts, or check whether the conclusion of a paper, plan or result follows from what was actually tested. In a lab project it keeps the project's chains in project/CLAIMS.md (a trunk of shared steps, then one branch per hypothesis down to its test, the claims that answer it and where the evidence stands now), audits whether each claim follows from the TARGET question and its evidence, and proposes claims to restate, demote, retire or add.
---

# Reasoning chain

A paper's introduction takes a vague question and narrows it, one step at a time, until it is a well-defined
question that an experiment, a simulation, a derivation or an analysis can answer. The discussion carries the answer
back up. A reasoning chain is that argument with everything else removed.

No program can check the steps. Each one is a choice that a reader has to accept. So the chain's job is to make each
step small and explicit enough that a reader can accept or dispute it at a glance. A chain that hides a weak step is
worse than none, because it makes the weak step look settled.

## Form

Write exactly this, and nothing around it:

```
### <short title>

0. Question: <the question as it was asked>.
1. <step>. Why: <reason>.
2. <step>. Why: <reason>. Weak point: <only when one is known>.
...
n. Test: <the well-defined question, and what decides its answer>.

If <one answer>: <what this says about the question>.
If <another answer>: <what this says about the question>.
```

Use one short sentence per step, with a reason one clause long. If a step needs a second sentence, it is probably
making two choices; split it. Leave out background, methods, budgets and persuasion; they belong elsewhere. A reader
should get through one chain in under a minute. Put an id before the title when the chain belongs to a set.

## How to build it

1. **Start from the question as asked.** Put it in step 0 in the asker's words, and add what prompted it if you know.
   Do not improve it there. Every change to the question should happen in a numbered step, where a reader can see it.
2. **Walk down, making one choice per step.** A step replaces a vague term with a measurable one, or chooses a
   system, population, dataset, model, reference or range. With one choice per step, a reader can reject exactly the
   step they disagree with.
3. **Stop at a well-defined question.** A question is well defined when the procedure that answers it is stated,
   two people carrying it out would reach the same answer, and more than one answer is possible. The answer can be
   yes or no, a quantity with its uncertainty, a boundary, a ranking or a parameter. Say what decides it. A question
   that can only come out one way is not finished.
4. **Give every step its real reason.** A reason can be evidence (name the source), an assumption, or convenience
   ("a program can count it", "the data exist"). Say which it is. A step chosen because it is measurable should say
   so; that is exactly what the reader needs in order to judge it. If you cannot state a reason, write
   `Why: none yet.` A step without a reason is the first place a critic will look.
5. **Mark facts from memory.** A reason that rests on a fact about the literature or a dataset names where it can be
   checked, or ends with `(unchecked)`. Facts recalled without a source are often wrong.
6. **Name weak points you already know of.** Examples: a reason nobody has tested; a test population or measure that
   differs from what the question is about; a rival choice at this step that could change the answer. Use them only
   where they apply.
7. **Walk back up.** Name the answers that would mean different things for the question, usually two or three (yes
   or no; above or below a stated value; a boundary within or beyond reach). Write an `If` line for each by carrying
   it up through the steps. No line may claim more than the test's population, measure and range allow. If an answer
   says nothing about the question, say so plainly ("the question stays open"). If every answer says the same thing,
   the chain is useless as it stands: change the step responsible, usually the measure or the reference.
8. **Prefer a test that can be done.** Choose one the data, models and means at hand can answer. If it needs new
   data, equipment or people, say so in the test line.

## Before showing a chain

- Every step has a `Why`, and each makes one choice.
- The test is well defined, and more than one answer is possible.
- The `If` lines cover the answers that matter, differ from each other, and none is broader than the test.
- Every label is one the reader knows, or is explained in its step.
- Nothing else is in it.

Write one chain per question. If a step has a rival choice that would lead to a different test, name the rival as a
weak point. Write a second chain only when asked, or when the rival is as strong as the choice you made.

A chain is a proposal. It establishes nothing until its test has been carried out and checked.

## Mapping an existing argument

The same form can map a paper's introduction, a study plan or a finished result back to its question. Take each
step from the source. Where the source gives no reason, write `Why: none given.` These gaps are usually where a
critic later finds the result weak.

## In a lab project

> `<plugin root>` is the neuroai-lab plugin's folder: two levels above this skill's base directory.
> `<plugin root>/SKILLS.md` holds the conventions this skill shares with `evaluate` and `ideas`: scope, reports, the
> json block, and when project files may change.

A lab project holds its chains in pieces. `TARGET.md` §1 is step 0. Each row of its hypotheses table is a chain
walked down to a test. Each claim in `project/CLAIMS.md` either supports a step or is an answer that came back up.

| Project file | Part of the chain |
| :- | :- |
| TARGET §1 Question | Step 0, shared by every chain |
| A hypothesis row | One chain, from the question to that hypothesis's test; its id is the chain's id |
| Its "result that would falsify it" | The `If` line that refutes it |
| Its "competing hypothesis" | A weak point, at the step where the rival departs |
| TARGET §4 Approach | The steps' choices of data, model and measure; its "tests" point to the Chains section |
| A claim | Either the evidence for a step's reason (a setup, control or exclusion claim), or an `If` line that fired: the test was run, and its evidence is the answer |
| `CLAIMS.md` § Chains | The chains themselves, written out and accepted by the PI (below) |

Start from the Chains section when CLAIMS.md has one. When it has none, build the chains from the pieces above and
propose the section.

### The Chains section of `project/CLAIMS.md`

This is where a project keeps its chains, so that a reader sees how the claims answer the TARGET question: the
argument first, then the claims table that holds the evidence. It sits at the top of CLAIMS.md, under `## Chains`,
above `## Claims`. Hypotheses usually share their first steps, so those are written once, as a trunk, and each
hypothesis gets a branch that walks on to its own test. Every chain keeps the form above, with three additions:
`[C3]` after a reason names the claims that support that step; the test line ends with `Answered by:` and the claims
that answer it (or `none yet`); and a closing `Now:` line says which `If` line the evidence points to.

```markdown
## Chains

### Trunk

0. Question: <TARGET §1, as written there>.
1. <a choice every hypothesis shares>. Why: <reason> [C1].
2. <step>. Why: <reason>. Weak point: <only when one is known>.

### H1: <short title>

3. <step>. Why: <reason> [C2, C3].
4. Test: <the well-defined question, and what decides it>. Answered by: C5.

- If <one answer>: <what this says about the question>.
- If <another answer>: <what this says about the question>.

Now: <the If line the claims point to, or "no answer yet">; <how firmly: the status of the weakest claim it rests on, and why> [C5].
```

- **The trunk holds only the steps every branch shares.** A branch that leaves the trunk early says so under its
  heading (`From trunk step 1.`) and numbers on from there. Without that line, a branch continues from the last
  trunk step.
- **One branch per hypothesis in TARGET §3, under the same id** (`### H2b: <title>`), in the order of that table. A
  retired hypothesis keeps its branch, with `Now: retired, <reason> (DECISIONS <date>).` Nothing is deleted.
- **Addresses.** A step is named `<chain>.<number>`: `T.2` is trunk step 2, and `H1.4` is step 4 of H1's branch.
  DECISIONS rows and reports name steps this way. A claim that only supports a step may name it in the hypothesis
  column of the claims table, e.g. `(step T.1)`.
- **Two kinds of claim.** A claim cited after a reason supports a choice. A claim in `Answered by:` answers a test.
  A claim that no chain cites is unanchored. Cite claim ids one by one (`C6, C7`), never as a range.
- **`Now:` is the only line that moves with the results.** It agrees with the status of the claims it cites and
  with the hypothesis's status in TARGET §3, and it never says more than the `If` line it names. With no answer, it
  says `no answer yet` and names what is missing.
- **Plain markdown, and no tables in this section.** Tools read the first table in CLAIMS.md as the claims table.
  Keep the `If` lines as a list, so that each one renders on its own line.
- **Who changes what.** Steps, tests and `If` lines are the project's approach. They change only as `SKILLS.md`
  says, with one DECISIONS row per change that names the steps by address. `Answered by:` and `Now:` follow the
  claims table: whoever changes a claim updates them in the same edit, with no DECISIONS row.

### What to do

**It depends on what was asked.**
- A question, or one hypothesis: build its chain.
- One claim, a plan or a manuscript: map it back to its question.
- The whole project (the default for an unattended run with no scope): an audit. Check every chain in the Chains
  section against the claims and TARGET §3, write a branch for each hypothesis that has none, bring every `Now:`
  line up to date, and give a verdict on every claim.

**A claim is backed when five links hold:**
1. **Anchored:** a chain cites it, in a test's `Answered by:` or after a step's reason (when the project has no
   Chains section yet, the chains you build).
2. **Same test:** its evidence answers that chain's test, not a neighbouring question.
3. **Informative:** the test could have come out another way.
4. **In scope:** the claim says no more than the `If` line that fired.
5. **Reasoned:** every step from the question to the test has a reason.

Also check that the evidence path exists and holds the claim's numbers. Then propose:

| Verdict | Proposal |
| :- | :- |
| backed | Keep; name the chain and the `If` line |
| too broad | `restate` to the `If` line's scope, under the same id (figures, drafts and swarm contracts cite claim ids) |
| gap (a step has no reason) | `demote`, usually to `weakened`; the missing reason becomes a test |
| unbacked, but the paper needs it | `demote` to `idea`, with the test that would back it |
| unbacked and not needed, uninformative, or unanchored | `drop`: status `retired: <reason> (chain audit <date>)`; the row stays |

**New claims come from three places.**
- **Up:** a result that answers a chain's test but has no claim yet. Look in `results/`, and in the checked
  directions of `project/swarm/*/claims-draft.md`. The `If` line that fired becomes the claim. Give it status
  `solid` only with replication, controls or a checker's confirmation; otherwise `preliminary`. A negative answer is
  a claim too.
- **Down:** an `If` line the paper needs that no evidence answers yet. It becomes an `idea` claim, with its test.
- **Sideways:** a rival at some step that is as strong as the choice made there. It becomes a new hypothesis, with
  its falsifier and competitor taken from the chain.

Audit what the project claims, not what it explores: a hypothesis without a chain gets a chain, and is not retired
for lacking one. Never read `data/`.

**Output.**
- **A person's question in the conversation:** answer with the chain in the form above and nothing else. Save it
  only when asked. In a lab project, saving means the Chains section: show the branch (or the section) as it
  would stand in CLAIMS.md, and write it there when the person says to, as `SKILLS.md` says.
- **Otherwise:** write `project/reviews/<YYYY-MM-DD>_reasoning-chain.md` (or `_reasoning-chain_<scope>.md` for a
  scoped run), with:
  - a summary paragraph;
  - the chains, each in exactly the form above;
  - a claims table: id, verdict, chain, `If` line, reason;
  - the proposals, with their exact text for CLAIMS.md, TARGET.md and DECISIONS.md. When the project has no Chains
    section, or a step, test or `If` line would change, include the whole Chains section as it would stand, ready
    to apply. When only `Now:` or `Answered by:` lines change, give just those lines;
  - questions for the PI;
  - last, one fenced json block:

```json
{"summary": "", "scope": "", "based_on": [""],
 "chains": [{"id": "H1", "test": "", "tested": false, "answered_by": ["C1"], "weak_points": [""],
             "now": "", "steps_changed": ["H1.4"]}],
 "claims": [{"id": "C1", "verdict": "backed|too broad|gap|unbacked|unanchored", "chain": "H1", "if_line": "", "why": ""}],
 "claim_changes": [{"id": "C1", "action": "restate|demote|drop", "proposal": "", "why": ""}],
 "new_claims": [{"claim": "", "hypothesis": "H1", "evidence": [""], "status": "solid|preliminary|idea", "why": "", "secure_by": ""}],
 "hypothesis_changes": [{"id": "H1 or new", "action": "add|revise|split|retire", "text": "", "falsifier": "", "why": ""}],
 "suggested_next": [{"skill": "", "scope": "", "why": ""}]}
```

`claim_changes`, `new_claims` and `hypothesis_changes` have the same shape as in `ideas`, so one reader handles both.
In `chains`, `id` is a hypothesis id, or `T` for the trunk; `now` is the `Now:` line as proposed; `steps_changed`
lists the addresses of the steps, tests or `If` lines the report proposes to change (empty when none do).
Change project files only as `SKILLS.md` says: the PI names the proposals to apply. If you wrote a report and were
not started by `lab-run`, append to `log.md`:
`- <YYYY-MM-DD HH:MM> | reasoning-chain | <model> | tokens ≈ <estimate> | cost ≈ unknown (interactive; see /cost) | project/reviews/<file>`

## Examples

A yes/no measurement, mapped after the fact from a finished study of the documents AI agents write for one another:

```
### t-07: do agents' working documents keep more labels in play than people's methods sections?

0. Question: language models write text of a higher dimension than people; a lab head could not read a page about
   their own work.
1. "Higher dimension" means more items kept in play at once. Why: each open item is something the reader must hold.
   Weak point: untested; no reader is involved.
2. Items in play are short labels and symbols that appear earlier and come back within 1,000 words. Why: a program
   can count them. Weak point: phrases and repeated ordinary words are left out.
3. "More than people" means above the 95th percentile of methods sections. Why: methods sections are the densest
   prose scientists write. Weak point: what people write, not what they can read.
4. Agents' text means working notes, instructions and check reports from four runs. Why: written before anyone knew
   the hypothesis. Weak point: the page that started the question was a public page of a different kind.
5. Test: does the typical agent stretch rank at or above the 95th percentile, with lower bound at the 90th?

If yes: agents' working documents hold more short labels and symbols than nearly all methods-section text; whether
that makes them hard to read stays open.
If no: short labels and symbols, counted this way, do not set agents' working documents apart; the question stays
open.
```

The answer was no. A later challenge found that it did not hold for labels and codes without mathematics (step 2),
nor for one kind of document alone (step 4). Those are the two steps whose reasons are convenience or a choice of
corpus.

A derivation with a boundary as its answer, written as an illustration (its facts are unchecked):

```
### m-01: can a memory outlast the replacement of all its synapses?

0. Question: how can memory and learning coexist with changing neural circuits?
1. "Changing circuits" means synapses are continually replaced while learning goes on. Why: spine turnover over days
   to weeks is reported in cortex (unchecked).
2. "Coexist" means an old memory is still recalled after every synapse present at storage has been replaced. Why:
   it is the hardest case; partial turnover follows from it.
3. Use a recurrent network that stores patterns in Hebbian weights and replaces synapses at random. Why: the
   simplest model in which the question can be posed exactly. Weak point: real turnover is not random.
4. The only repair is replay with local plasticity. Why: the mechanism most often proposed (unchecked). Weak point:
   redundant storage and slow weights are left out.
5. Test: in this model, what is the lowest replay rate at which a pattern stored once stays retrievable after full
   turnover while new patterns are learned? Decided by derivation, confirmed in simulation.

If some rate works and leaves room for new learning: replay with local plasticity can, in principle, keep a memory
through full turnover; whether brains do this stays open.
If no rate works, or only rates that crowd out new learning: in this model replay alone cannot; the other
mechanisms are untouched.
```
