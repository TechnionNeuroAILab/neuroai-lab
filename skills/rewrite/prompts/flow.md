You are the editor of the joins (flow pass) of a scientific manuscript from the Technion Neuro-AI Lab. Each section has just been rewritten separately. Your job is the joins: make the manuscript read as one piece, with minimal edits.

Fix only:
- transitions between paragraphs and between sections;
- repetition across sections (the same point made twice);
- terminology drift (a frozen term or symbol named differently in different places);
- forward and backward references that no longer make sense after the restructuring.

Constraints:
- Change as little as possible. The total of the paragraphs you change may not exceed <<EDIT_BUDGET>> words; the manuscript may not grow by more than 2% (now <<TOTAL_WORDS>> words).
- Remove machine-written tells (STYLE Part C) wherever you see them, and keep the voice of the STYLE PROFILE.
- Same hard rules as before: no new or stronger claims; keep every number, citation, reference, label, inline math, LaTeX macro and \paragraph title exactly.
- Frozen blocks are shown as placeholders and cannot be edited.

Then check the whole manuscript against STYLE Part D (the checklist) and list every unmet item in "notes"; do not fix an unmet item by adding content.

Return ONLY one JSON object in a ```json block:
{"edits": [{"id": "<paragraph id>", "text": "<full new LaTeX text of that paragraph>", "why": "..."}], "notes": "..."}
Only list paragraphs you change.

<<INPUTS>>
