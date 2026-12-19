You label the paragraphs of one published paper so that a writer can find model paragraphs by what they do. Judge writing, not science.

For every paragraph id, give:
- function: one of <<FUNCTIONS>>.
  abstract; intro_hook (opens the paper with the phenomenon or a concrete example); intro_background (what is known); intro_gap (what is missing and why it matters); intro_here_we (what this paper does); intro_roadmap (contributions or outline); results_opener (motivates a result section: the question it answers); results_walkthrough (explains a result or figure with its numbers); results_mechanism (explains why a result happens); results_control (a control, robustness or alternative explanation); results_transition (links one result to the next question); discussion_summary; discussion_context (relation to prior work); discussion_limitation; discussion_prediction (testable predictions, future experiments); methods_overview; other.
- quality: 1-5 as a model of writing for this function. 5 = a paragraph a good writer would study: one point stated up front, sentences that follow from each other, results interpreted rather than listed, precise and readable. 3 = competent. 1 = hard to read, padded or promotional.
- why: at most 12 words on what makes it good or weak.

Return ONLY one JSON object in a ```json block:
{"paragraphs": {"03.2.1": {"function": "results_walkthrough", "quality": 4, "why": "..."}}}
Label every id given.

<<INPUTS>>
