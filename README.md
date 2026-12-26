# Ordered cubic Ising pressure

[13-page proof](proof.pdf) · [Text](proof.md) · [Coefficient data](theta.json) · [Log](log.md)

Does the isotropic, zero-field **low-temperature** germ satisfy any algebraic ODE? This question is stated in [ALLVERSE Team, Section 8.2](https://arxiv.org/abs/2612.38610v1). We prove restrictions including an obstruction to two-term identities at every Euler derivative order. We do not decide the general question.

## Reproduction

Use Python 3.12 in this directory without optimization flags. The primary calculation needs only the standard library. Allow about a gigabyte of memory for the larger transfers; run them sequentially.

```
python3 -B boxes.py theta.json
python3 -B ranks.py
python3 -B controls.py
python3 -B test_relation.py false-fit.json
```

The first command computes 27 coefficients including degree zero from scratch, then checks the file. The entries are those of the **first Euler derivative** of F, not of F itself. The second verifies the ranks in Section 9 by exact integer arithmetic. Controls include direct sums on small boxes, rejection of malformed polynomials and a test that a vanishing truncation can be inconclusive. The last command refutes a polynomial first failing at degree 26.

For a separate transfer and polynomial check, use a C++20 compiler and SymPy (tested with 1.14.0):

```
g++ -std=c++20 -O3 spin.cpp -o spin
./spin > spin.out
python3 -B spin.py spin.out
python3 -B audit.py spin.out
```

The modular calculation recomputes the coefficients by site updates and subtraction of smaller boxes. It is a consistency check on the primary integer calculation. The audit constructs the polynomial columns by a second method, checks the ranks and reproduces the primitive null vector defining [false-fit.json](false-fit.json).

## Refute a proposed identity

Give [test_relation.py](test_relation.py) a JSON array of integer rows. Each row is `[c, a, j, b1, b2, ...]` for the monomial with coefficient c and powers a of t, j of F, then b1 of the first Euler derivative, b2 of the second, etc. Omitted trailing powers are zero; exponents are nonnegative. For instance, the following tests the second Euler derivative minus three times the first:

```json
[[1,0,0,0,1],[-3,0,0,1]]
```

It returns a nonzero coefficient 30 at degree 5 for the group of terms with pressure exponent zero. Section 5 proves the validity of checking each pressure exponent separately. If the tested terms all vanish, the result is inconclusive. The program cannot confirm a positive answer, even if a candidate matches every supplied coefficient.

Build the PDF with Pandoc and TeX Live including the packages in [layout.tex](layout.tex):

```
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

Proposer contributions including guidance and computing resources: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal shares. OpenAI Codex (gpt-6.3-astra xhigh) and software are disclosed in the log.
