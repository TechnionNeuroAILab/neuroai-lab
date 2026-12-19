# Scientific and writing style (example profile)

The style guide that ships with the plugin, a general version of the one the Technion Neuro-AI Lab uses. Every skill
that writes or checks prose reads the lab profile's `STYLE.md`; this file is the stand-in until a lab writes its own.
It works as is for most computational and systems neuroscience papers. Adapt Parts A and B to your lab.

## Part A: Scientific style (how we do science)
1. **Start from the simplest model that could work.** Null models before specialized ones. State what the model deliberately lacks (for example: no recurrence, no plasticity).
2. **Define "simple".** Prefer analytic results, closed forms or provable bounds, then confirm with simulation.
3. **Pose competing hypotheses and design the dissociation.** "Either … or …" (use vs reshape the map; context-setting vs biasing vs driving), plus a manipulation that separates them (controlled replay, sham feedback, ablation).
4. **Theory → prediction → data, across scales.** Link synapses to networks to recordings to behavior. Predictions are stated so that they could fail.
5. **Quantitative sanity checks.** Back-of-envelope numbers, and checks reported so that the numbers need not be taken on trust.
6. **Calibrated honesty.** Size every claim to its evidence and state its scope positively, where the result is reported (e.g. "the result holds exactly under assumptions A and B; Section 5 measures how far it carries beyond them"). Never a list of what is not claimed. Report negative and null results. Correct earlier claims openly.
7. **Pre-specified criteria.** In grants and plans, every milestone has a decision criterion and a fallback.
8. **Reproducibility.** One script regenerates each figure; replications and corrections are credited.

## Part B: Writing style

### Abstract (template)
1. Broad principle or phenomenon, one sentence.
2. Tension or gap: "Yet / However … it remains unknown whether …".
3. "Here we …" plus the approach in one clause.
4. Findings, with one or two key numbers, written as linked sentences (an enumeration only when the findings really are parallel).
5. Mechanism or explanation in one sentence.
6. "Thus, …": the general claim, sized to the evidence.

### Introduction
- **Hook:** an everyday example. Then the canonical view, then why it falls short, then a central question (often in italics or posed as a question), then "Here we …", then a roadmap of contributions.
- State the scope positively, in the paper's own terms: what the model or analysis is for and where it applies.

### Results
- Section titles are **full-sentence claims**.
- One figure, one claim. Captions are panel-by-panel (a-i), methodological, and state n and the test.
- Theory and simulation are overlaid on data wherever possible.

### Discussion
- Restate the claim in one sentence, with its scope stated positively (one sentence; never a "what we do and do not claim" paragraph). Then the limitations, each with what would resolve it. Then predictions an experimentalist could test. Then links to AI.

### Sentence level
- **Write for a scientist outside the subfield.** Define each term at first use, say why each step is taken, and after every result say what it means ("a fall of this size means …"). Explanation is content, not padding.
- **Link every sentence to the one before.** Familiar information first, new information at the end of the sentence, where the stress falls. Make the relation explicit (because, so, which, whereas, by contrast, this + noun). A paragraph is an argument, not a list.
- **Vary sentence length.** Most sentences carry a claim and its reason or condition (about 18-26 words); short sentences mark the pivots and the conclusions. A run of short unlinked sentences reads as machine-made as much as a run of long ones.
- **One point per paragraph,** stated in its first sentence; the rest supports, explains or qualifies it; the last sentence hands over to the next paragraph.
- The active "we" for what we did; the present tense for what the results show.
- **Results prose interprets.** Name what the reader should see in the figure, the number that shows it, and why it matters for the question; never only "Fig 2B shows X".
- Hedge in proportion to the evidence: "suggests" for correlational data, "we show" for derivations and controlled simulations. Avoid stacking hedges ("appeared to possibly indicate"). Under-claiming is also a defect: state a derived or well-controlled result plainly.
- Coin or define one key term and use it consistently.
- Use analogies that teach (sheet of paper vs Swiss roll; marble in a valley), at most one per section.

### Grants (template)
- Bold run-in heads.
- Numbered hypotheses (H1-H3), each with "discriminating predictions".
- Aims with Question / Rationale / Expected outcome / Risk and fallback.
- A "Why now?" paragraph.
- Preliminary-result figures.
- A milestones table with decision criteria.
- Front-load the logic.

### Figures
- Fig. 1 is a schematic of the model or task, often captioned as a question.
- Theory curves over data, light/dark-safe colors, every panel labeled.

## Part C: Habits to avoid
- **Stacked hedges and vague verbs:** "appeared to", "possibly indicated", "potential".
- **Adverb inflation in abstracts:** "Interestingly / Remarkably / Strikingly". Keep at most one.
- **Unsupported novelty claims:** "to the best of our knowledge … novel", "pioneering an uncharted path", "uniquely integrates". Show the novelty instead.
- **Leftovers:** placeholder text, template captions from another paper, "Blabla", "??" references, LLM boilerplate in intros. A pre-submission check must catch these.
- **Small non-native slips** in informal notes. A copy-edit pass is always needed before anything goes out.
- **Version drift:** metric names that change across versions. Freeze the names in CLAIMS.md.
- **Machine-written tells** (readers notice them at once): "crucially", "notably", "importantly", "moreover/furthermore" chains, "delve", "landscape", "tapestry", "intricate", "underscore", "pivotal", "leverage", "plays a key role", "sheds light", "paves the way", "a testament to"; sentences ending in ", making/enabling/highlighting …"; "not only … but also"; lists of three where two items would do; a closing sentence that restates the paragraph; promotional adjectives ("novel", "powerful", "unprecedented").
- **Choppy prose:** strings of short sentences with no connectors, each a separate fact; enumerations ("First … Second … Third …") where the points are not parallel.
- **Compression that removes the explanation:** a definition, the reason for a step or the meaning of a number cut to save words. Cut repetition instead.

## Part D: Checklist (used by the evaluate skill)
- [ ] Abstract follows the template (gap, "Here we", findings, "Thus").
- [ ] The central question is stated explicitly, once.
- [ ] Competing hypotheses are named, with the result that would separate them.
- [ ] A minimal/null model or baseline is included.
- [ ] Every claim maps to a figure and a script (CLAIMS.md).
- [ ] Scope stated positively in one sentence (no "what we do and do not claim" lists); limitations stated as predictions.
- [ ] Hedging matches the evidence (neither over- nor under-claimed); at most one "Interestingly".
- [ ] No machine-written tells (Part C); sentences linked; rhythm varied; every result interpreted.
- [ ] No placeholders, stray comments or template leftovers.
- [ ] Key terms are defined once and used consistently.

## How skills use this file
The same contract for every skill that writes or edits prose (`draft`, `rewrite`; `evaluate` and `presubmit` check):
- **Part A (scientific style):** the argument and its structure: the aims of a draft, the plan of a rewrite (question, competing hypotheses, null model, dissociation).
- **Part B (writing style):** every sentence written or rewritten: the abstract template, the pattern of each section, the sentence level and the figures.
- **Part C (habits to avoid):** checked on the finished text before it is compiled or returned; also part of the rewrite scorer's style score.
- **Part D (checklist):** the final check; unmet items are reported, not papered over with new content.
- **The style corpus** (`project/writing/corpus/<date>/`, made by `style-corpus`): `style_profile.md` describes how the strongest close papers in the target venue write, and `exemplars.jsonl` gives model paragraphs by function. Writers follow the profile and imitate the order and rhythm of the exemplars for the paragraph's function, never their words (no run of 8 or more words in common). Where the profile and this file disagree on register or rhythm, the profile wins for that venue; Part A and the honesty rules always win.
- These rules never justify adding a claim, a result or a citation.
