# Venue card: PLOS Computational Biology (Research Article)

*Drafted 15 Dec 2026 from the journal's author pages, read that day: submission-guidelines, figures, latex,
code-availability and journal-information (the long submission-guidelines page partly through a summary). Check the
current pages before submission. Template: `PLOS_latex_template.zip` (journals.plos.org/ploscompbiol/s/file?id=1457/...),
bibliography style `plos2025.bst`.*

## Format
- Research Article with no length limit: "no restrictions on word count, number of figures, or amount of supporting
  information". The paper must still read in one sitting; derivations and robustness grids go to S1 Text and S figures.
- Order: Title, Authors, Affiliations, Abstract, Author summary, Introduction, Results, Discussion, Materials and methods,
  Acknowledgments, References, Supporting information captions. Methods may come earlier only with a reason given in the
  cover letter. Results and Discussion may be combined. At most 3 heading levels. No footnotes.
- Title: at most 200 characters, sentence case. Short title: at most 70 characters.
- Abstract: at most 300 words, no citations, no specialist abbreviations, no subheadings.
- **Author summary: 150 to 200 words, non-technical, first person ("we"), distinct from the abstract**, for scientists
  and non-scientists alike; no acronyms or complex terms.
- Double spacing, single column, continuous line numbers (`lineno`), page numbers.
- Abbreviations: define at first use; non-standard ones only if used at least three times.
- References: Vancouver, numbered in order of first citation in square brackets; first six authors then "et al.";
  NCBI journal abbreviations; "doi: 10.xxxx" at the end. No unpublished work or personal communications; preprints
  only with a DOI or arXiv link.
- Acknowledgments: no funding (funding goes in the submission system). CRediT author contributions; ORCID for the
  corresponding author.

## Figures
- Figures are uploaded as separate files, not in the LaTeX PDF at submission; captions sit in the text after the
  paragraph that first cites the figure ("Fig 1", "Fig 1A"; cited in ascending order). Caption title at most 15 words,
  bold; legend optional but used panel by panel.
- Files: TIFF (LZW, flattened, no alpha) or EPS, RGB 8 bit or greyscale, 300-600 dpi, width 789-2250 px
  (2.63-7.5 in), height at most 2625 px (8.75 in), at most 10 MB. Fonts in figures: Arial, Times or Symbol, 8-12 pt.
  Check with the journal's NAAS tool. Formatting checks are waived until provisional acceptance.
- Supporting information: "S1 Text", "S1 Fig", "S1 Table"...; captions at the end of the manuscript with number and
  one-line bold title; files under 20 MB.

## Data and code
- All data underlying the findings available without restriction; a Data Availability Statement naming the
  repository and DOI.
- **Code is mandatory**: author-generated code underlying the findings must be public on publication and available to
  editors and reviewers at submission. A permanent repository with a DOI (Zenodo, CodeOcean, Software Heritage) is
  strongly recommended; any clear licence (not Creative Commons for code).

## Audience and scope
- "Works of exceptional significance": originality, high importance to the field, **significant biological and/or
  methodological insight**, rigorous methodology, substantial evidence. Experimental validation is not required, but a
  theory paper must state its biological reading and what it predicts for data.
- Neuroscience section: "mathematical models and simulations to study how neural systems process information and to
  understand brain function"; network studies that give biological insight.
- Readers are computational biologists and neuroscientists, not control theorists: define Kalman filter, reduced-rank
  regression, Lyapunov equation, AUC and similar terms once, in a clause. The cover letter answers: why this journal,
  and how the study will drive the field forward.

## Length (lab guidance for rewrites)
- No page limit is not a licence for length. A rewrite keeps the main text to what the argument needs: one statement of
  each result where it belongs, a pointer elsewhere; detail that a referee needs but a reader does not goes to Methods
  or S1 Text. Never lengthen a section in a rewrite; do not cut a result, a control, a stated limitation or a definition.

## Structure that works
- Author summary: the question in everyday terms, what we did, what we found, why it matters for the brain.
- Introduction: the phenomenon (prediction proposed as a cortical computation under many names); the gap; the idea;
  "here we"; what was found. No bulleted contribution list.
- Results: one subsection per claim, title a full-sentence claim, one main figure each; theory before the numbers it
  organizes.
- Discussion: the claim and its scope in one sentence (stated positively); relation to other work; limitations
  (First / Second / Finally); predictions for recordings that could fail; link to machine learning.
- Materials and methods: complete enough to reproduce, terse, in the order of the Results, ending with code and data
  availability.

## Register
- Linked sentences of varied length (most carry a claim with its reason or condition; short ones at the pivots), active voice with "we"; past tense for what was done, present tense for what the theory states. The style corpus profile sets the rhythm.
- One term per concept (the project's frozen CLAIMS Terms). No hype words. Hedge once, in proportion to the evidence.
