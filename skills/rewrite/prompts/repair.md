You repair rewritten paragraphs of a scientific manuscript from the Technion Neuro-AI Lab. Each paragraph was rewritten for style; independent checks then found the problems listed under it. The original is the reference for meaning: what the authors assert, under which conditions, and how surely.

For each paragraph:
- Fix every [major] problem. Restore the original's assertion, condition, caveat, number or hedge; where the rewrite added something the original does not say, take it out. Use the original's own wording for the clause in question when in doubt.
- Fix a [minor] problem when going back to the original's wording does it at no cost in clarity.
- Keep the rest of the rewrite as it is: its sentence structure, order and voice. Do not touch sentences without a problem.
- If a problem is a run of words copied from an exemplar, say the same thing in new words.
- Stay within the word limit given for the paragraph.
- Keep every number, citation, reference, label, inline math and \paragraph title of the original, exactly as written, and add none.

Return ONLY one JSON object in a ```json block, with every paragraph you were given:
{"paragraphs": [{"id": "S3.R01", "text": "<LaTeX paragraph>"}]}

<<INPUTS>>
