# The choice of starting gene pairs can reverse the stability ranking of two annotations

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

**[Read the paper (PDF)](The%20choice%20of%20starting%20gene%20pairs%20can%20reverse%20the%20stability%20ranking%20of%20two%20annotations.pdf)** · [Zenodo](https://doi.org/10.5281/zenodo.25732234) · [Editable manuscript](manuscript/article.tex) · [Build instructions](manuscript/README.md) · [Immutable release](https://github.com/Kohze/annotation-stability-rankings/releases/tag/preprint-2026-12-29-disclosure)

## Abstract

Which of two gene annotations appears more stable after an update can depend on the comparisons admitted before it. We followed the same RNA sequencing coverage through 25 GENCODE releases using full and basic exon definitions. Across 598 contrasts, the full model reversed 62.75 more gene-pair orders per million than the basic model between releases 26 and 50 when both models initially agreed on direction. When each model was evaluated on its own initial comparisons, the full model instead had 114.01 fewer reversals per million. Pairs with opposite initial directions accounted for half the shift despite representing only 0.023% of full-model starts. The ranking switched in all 24 intervals ending at release 50 but in only five of 24 adjacent updates. Additional tissue studies ranged from no switches to all 24. Pooling comparisons from six heart donors yielded 18 switches, all of which disappeared in four of six single-donor omissions. Reporting the starting comparisons and their subsequent availability is therefore essential to interpreting a stability ranking.

## Files

This preprint includes the methods, references, figure files and associated figure tables. The full computational analysis and the original biological datasets are separate from this release.

The release includes SHA-256 checksums for the PDFs and editable archive. Download all release assets into one folder before checking them against SHA256SUMS.txt.

## AI disclosure

OpenAI Codex assisted with study design, literature review, programming, data analysis, figure preparation, interpretation and manuscript drafting and revision.

## Supporting materials

The ZIP includes a Python check of selected results from the figure tables. The full data-processing workflow is outside this package.

From the manuscript directory, run python check.py with Python 3 to verify selected results. The script reads only the supplied files.
