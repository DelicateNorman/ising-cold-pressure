# Research checks · 26 December 2026 UTC

[Note](proof.pdf) · [19 selected technical events](trace.jsonl). Lines may be truncated; equation numbers refer to the linked originals.

**Question and status.** Read the low-temperature diagonal restriction at the end of Section 8.2, p. 11, in 2612.38610v1. Checked the normalization by runs and the two-variable scope of Theorem 1. Reviewed the distinction from the high-temperature germ and the logarithmic argument (Appendix E.2) in 2612.02396v1. Checked Theorem 6.8 and Appendices C and G of 2612.31314v1: varying magnetic field at fixed temperature is different from varying temperature along zero field. Also screened 2611.37518 on anisotropy. These preprints are references, not claims of independent validation of their full proofs.

Screened related titles, citations and identifiers for differential transcendence, holonomy, the simple-cubic pressure and low-temperature series through the services below. Some queries timed out or were rate limited. Checked the Physics Commons catalogs and issues through #8970 and opened five related problem cards (Section 11). We saw no statement of a resolution for this precise low-temperature question. This is a limited search, especially given how recent the source is.

**Checks.** The exact box transfer agreed with all 25 even-index table entries of hep-lat/9206020v1 through 48 broken bonds after multiplying the Euler derivative by four. We independently checked all coefficients through order 26 modulo 1000003, brute-forced six boxes and used a separate symbolic polynomial rank implementation. The initial through-24 calculation missed a rank for the fifth power example. The additional terms also reject a quadratic relation fitting through 25. Seven malformed or vacuous inputs, three refutations and an inconclusive case were checked. Direct rational calculation of the logarithmic valuations in Section 6 for m=1,3,9 and k=1 through 10 agreed; the all-order proof does not depend on those checks.

**Scope.** No claim of a new longest series. Finitely many coefficient tests cannot settle arbitrary order, derivative degree and coefficient degree. The artificial unit in Section 7 demonstrates a limit of the structural tests themselves.

Equal proposer contributions by Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), including guidance and computing resources. OpenAI Codex (gpt-6.3-astra xhigh), Python, SymPy, C++20, g++, Ruff, Pandoc, TeX Live, Poppler, ImageMagick, Git, GitHub CLI, curl, arXiv, Crossref, DataCite and OpenAlex.
