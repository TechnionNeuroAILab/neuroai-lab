# CogSci 2027 template (for the `draft` skill)

Source: https://github.com/neilbramley/cogscisoc (cloned 2026-12-10, CHANGELOG v2.2027.1), `latex/cogsci.sty` and
`latex/cogsci_full_paper_template.tex`. One change: the bibliography uses `\usepackage[natbibapa]{apacite}` with
BibTeX (`\bibliographystyle{apacite}`, `refs.bib`) instead of biblatex+biber, which are not installed on the lab server.
apacite produces APA references, and `\citet`/`\citep` work. Keep `\usepackage[anonymize=true]{cogsci}` for review;
switch to `anonymize=false` only for the camera-ready version. Check the official repository for a newer
version before submitting.
