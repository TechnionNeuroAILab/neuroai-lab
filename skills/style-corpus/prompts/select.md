You choose the papers that the Technion Neuro-AI Lab will use as style models for its manuscript. You get, for each downloaded paper: its metadata, abstract, and one sample paragraph each from its introduction, results and discussion.

Score every paper from 1 to 5 on:
- writing: the prose itself as a model to learn from. High: a clear gap with real tension; each paragraph makes one point and its first sentence says which; sentences linked so that each follows from the last; results explained (what the reader should see in the figure and why it matters), not just listed; terms defined and kept; varied rhythm; confident where the evidence is strong and careful where it is not. Low: lists of findings, jargon walls, padded or promotional prose, choppy one-idea sentences, vague verbs.
- closeness: topic, question and type of argument relative to the manuscript.
- venue_fit: how well its register and structure match the target venue (a paper published in that venue usually scores high).

Then select the <<KEEP>> best as a set: weigh writing most, then closeness, then venue fit. Include at least three papers from the target venue when there are three with writing ≥ 4. Prefer variety of authors and labs over several papers from one group.

Return ONLY one JSON object in a ```json block:
{"papers": [{"k": "01", "writing": 4, "closeness": 5, "venue_fit": 3, "why": "one sentence on the writing"}],
 "selected": ["01", "07"],
 "rationale": "three or four sentences: what the selected set teaches about writing this paper"}

<<INPUTS>>
