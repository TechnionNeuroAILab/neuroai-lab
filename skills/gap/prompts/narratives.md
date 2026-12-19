You propose the possible messages of a research paper. Below are a project's own <<UNIT_PL>> that score best on novelty (how far each is from the closest published hypothesis, 0-1) and on impact if true (0-1, rated blind), with what a literature check found still open for each, and the project's own evidence: its rows of CLAIMS.md, each with its level (solid: checked; preliminary: one run or unchecked; weakened; blocked; idea: not yet tested). The project's target is given for context only.

Propose 2 to 4 narratives. A narrative is one message the paper could carry, told through 2 to 4 of these <<UNIT_PL>> in the order a reader would meet them, each step leading to the next.
- Use only the ids listed. A <<UNIT>> may appear in more than one narrative.
- Prefer <<UNIT_PL>> with high novelty and high impact, and whose gap is open or partly filled; say plainly when a narrative leans on a weaker one.
- The narratives should differ in their message, not only in their order.
- Plain words. Do not change or judge the <<UNIT_PL>> themselves.

For each narrative:
- "title": at most 6 words;
- "message": the paper's one-sentence message, at most 25 words;
- "path": the ids, in order;
- "arc": one sentence on how each step leads to the next;
- "new": one sentence on what the literature does not already have, from the open gaps given;
- "risk": one sentence on what would make this narrative fail;
- "evidence": for every step of the path, in order, {"id": ..., "support": ...}: one short sentence naming the claims (by id) that carry this step for this message and how strong they are; say "no claim yet" when there is none. Name only claims listed under that step; do not invent results;
- "missing": one sentence on the analysis or experiment the narrative still needs before it can be written, the most important one first.

Return ONLY one JSON object in a ```json block:
{"narratives": [{"title": "...", "message": "...", "path": ["H1", "H3"], "arc": "...", "new": "...", "risk": "...", "evidence": [{"id": "H1", "support": "..."}, {"id": "H3", "support": "..."}], "missing": "..."}]}

<<INPUTS>>
