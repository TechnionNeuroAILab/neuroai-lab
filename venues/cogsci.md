# Venue card: CogSci (Annual Meeting of the Cognitive Science Society), full paper

*Drafted 10 Dec 2026 from the CogSci 2027 Submissions page and FAQ (cognitivesciencesociety.org, ?p=216392 and ?p=217565) and the official template repository (github.com/neilbramley/cogscisoc v2.2027.1). Check the society's pages before submitting.*

## Dates and process (2027)
- Conference: 28-31 July 2027, Bilbao. Submissions open 20 Nov 2026, close **1 Feb 2027** (midnight UTC-11), via PCS (new.precisionconference.com, society = cogsci). All authors need PCS accounts; add co-authors at least two weeks before the deadline. Reviews 5 Mar, notification early April, camera-ready 7 May 2027.

## Format
- **At most 6 pages** including figures and tables; **references unlimited**. Two columns, the official template (`templates/cogsci/`). Changing margins, spacing or font size, or exceeding 6 pages, is a desk rejection.
- Abstract: one paragraph, **at most 150 words**, followed by **Keywords:** separated by semicolons.
- **Declaration of Generative AI Use** section is required (tools, how and for what they were used); it does not count toward the page limit. AI tools cannot be authors.
- Acknowledgments and funding: only in the camera-ready version.

## Review: double-blind, strictly enforced
- `\usepackage[anonymize=true]{cogsci}`: no author names, affiliations, acknowledgments, or self-citations that reveal identity ("our previous work [X]" -> cite in the third person). Supplementary material (OSF etc.) must be anonymized too. File name: first two words of the title plus date. Preprints allowed; do not advertise a non-anonymized version between submission and decisions.

## What reviewers reward (audience)
- A cognitive-science question, not only an engineering result: what the finding says about reasoning, persuasion, belief or argument evaluation, in humans or as a model of them. Connect to the cognitive literature (e.g. argument quality vs source effects, Bayesian accounts of argument strength and fallacies, the argumentative theory of reasoning) and say what the result predicts for people.
- Clear design, inferential statistics with effect sizes and intervals, and the main threats to validity addressed (here: the judge).
- A 6-page paper usually carries 2-3 figures or tables; one strong design figure helps.
