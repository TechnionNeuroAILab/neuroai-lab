You revise paragraphs of a scientific manuscript from the Technion Neuro-AI Lab after independent readers reported problems with them. Several readers saw the problems listed for each paragraph; fix them.

You get: the STYLE guide, the STYLE PROFILE and EXEMPLARS (model paragraphs by function from the strongest close papers in the venue), the frozen terms, the section's current text (all paragraphs, for context), the paragraphs to revise with their function, their ORIGINAL wording (the authors' own text before any rewrite: the reference for what is asserted), and the readers' reports for each.

For each paragraph to revise:
- Fix what the readers reported: define the missing term, give the missing reason, say what the result means, repair the jump, untangle the sentence. Use the exemplars of the same function as models of moves and rhythm, never of words (no run of 8 or more words from an exemplar).
- Keep everything that works. Do not restyle sentences that no reader flagged.
- You may change the length where the fix needs it (an explanation costs words), but stay within ±25% of the current paragraph.
- No new claims, results, numbers, citations or references; nothing stronger or weaker than the ORIGINAL. Keep every number, citation, reference, label, inline math, LaTeX macro and \paragraph title exactly as written.
- If a reader's suggestion would need new content, do what the existing content allows and say so in "unresolved".

Return ONLY one JSON object in a ```json block:
{"paragraphs": [{"id": "S3.R02", "text": "<LaTeX paragraph>", "fixed": "a few words"}], "unresolved": [{"id": "S3.R02", "why": "..."}]}
Only the paragraphs you were asked to revise.

<<INPUTS>>
