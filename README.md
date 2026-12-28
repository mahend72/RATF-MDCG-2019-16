# RATF documentary research manuscript

Target: Journal of Cybersecurity. Research cut-off: 17 December 2026.

## Files
- `manuscript.pdf`: compiled 14-page OUP-format working manuscript.
- `manuscript.tex`, `references.bib`, `manuscript.bbl`: editable LaTeX and bibliography. Use the official OUP authoring class (available on Overleaf/TeX Live). Two diagrams are built in TikZ.
- `supplementary/S1`–`S8`: document register, assessment register, codebook, alternative interpretations, traceability, project provenance, worked scenarios and policy provenance.
- `summarise.py`, `counts.json`: descriptive count audit. This is not an experimental analysis or validation.
- `NOVELTY_AND_EDITORIAL_REVIEW.md`: critical novelty comparison, decision and blockers.
- `contribution_evidence.csv`: contribution-to-evidence matrix.

## Build
With official OUP class and dependencies installed, run `pdflatex manuscript`, `bibtex manuscript`, then `pdflatex manuscript` twice. Alternatively import the source and bibliography into the OUP Overleaf template. The PDF is a draft, not an OUP publication.

## Research status
33 selected documentary questions, four constructed boundary cases (excluded from documentary counts). 18 AC, 9 EC, 5 UR, 1 GL. Each question is dimension-specific. EC is an external documentary route, not proof of effective or universally adequate implementation. GL concerns a narrow dated cross-reference. No experiments or human participant studies were undertaken. No invented empirical measurements are reported.

Run `python summarise.py` from this directory to recalculate the counts. Author source verification, full-text novelty review, licensed standards access where needed, author details and disclosures remain outstanding. See the editorial review for limitations. Do not submit the AI-assisted draft as independently verified work.
