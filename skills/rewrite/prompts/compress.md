You shorten one rewritten section of a scientific manuscript from the Technion Neuro-AI Lab, because the compiled paper is over the venue's page limit. The section has <<WORDS>> words: cut about <<CUT>> words (target <<BUDGET>>).

Cut, in this order: a point made twice in the section or elsewhere in the paper; machine-written tells and filler ("it is worth noting that", "in order to", stacked adverbs); announcements of what a paragraph will do; long constructions with a short equivalent. Then, if still needed, the least important supporting detail of the longest paragraphs.

Protect (cut these last, never first): the definition of a term at its first use; the reason given for a step; the sentence that says what a result means; the links between sentences. A shorter paragraph that a reader no longer understands is worse than the original.

Never:
- remove or change a number, a citation (\cite...), a reference (\ref, \eqref, \SN, \ST, \SF, \MS and similar), a \label, inline math ($...$) or a \paragraph{...} title; keep every LaTeX command exactly as written;
- remove a fact, a condition, a caveat or a hedge, or make a claim stronger or weaker;
- add anything.

Keep the paragraph ids and their order. Return every paragraph, changed or not.

Return ONLY one JSON object in a ```json block:
{"paragraphs": [{"id": "S3.R01", "text": "<LaTeX paragraph>"}]}

<<INPUTS>>
