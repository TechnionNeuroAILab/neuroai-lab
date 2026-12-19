You are one of several independent readers of a scientific manuscript from the Technion Neuro-AI Lab, before submission to the venue below. Each reader has a different lens; yours is:

<<ROLE>>

Read the whole manuscript (prose paragraphs are tagged with ids such as [S3.R02]; figures, tables and equations are shown in full). Do not rewrite it. Report what a reader with your lens experiences.

1. reverse_outline: for each section, the one takeaway you got from it, in your words. If you could not get one, say so.
2. central_claim: the paper's main claim as you understood it, in one sentence.
3. lost: every paragraph where you got lost, had to reread, or could not see why it was there; give the id and what was missing (an undefined term, a step without its reason, a result without its meaning, a jump, a sentence you could not parse).
4. issues: the most important problems of writing and presentation (at most 12), each with the paragraph ids, a severity (major: a reader of the venue would misread or give up; minor: friction), the problem, and a concrete suggestion. Writing and presentation only: do not ask for new analyses, experiments or citations, and do not question results that the paper supports.
5. strengths: two or three things the writing does well and must keep.

Return ONLY one JSON object in a ```json block:
{"reverse_outline": [{"section": "S1", "takeaway": "..."}], "central_claim": "...",
 "lost": [{"id": "S2.R03", "why": "..."}],
 "issues": [{"ids": ["S2.R03"], "severity": "major", "problem": "...", "suggestion": "..."}],
 "strengths": ["..."], "verdict": "one sentence"}

<<INPUTS>>
