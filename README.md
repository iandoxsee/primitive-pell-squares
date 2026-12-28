# Squares among the primitive factors of the Pell sequence

**Ian Doxsee** · [Project website](https://iandoxsee.github.io/primitive-pell-squares/) · [Offline HTML](https://github.com/iandoxsee/primitive-pell-squares/raw/refs/heads/main/index.html) · [Read the paper (PDF)](primitive-pell-squares.pdf) · [LaTeX source](paper/main.tex) · [Verification programs](paper/anc) · [Audit](research/pell-audit.md)

A proposed computer-assisted proof of Robinson’s square problem for primitive Pell factors, with the manuscript, verification code, and audit notes.

![The 169 cells at index 7 form a 13 by 13 square. The 961 cells at index 30 form a 31 by 31 square.](squares.svg)

## What is the question?

Start with 0 and 1. Double the last number and add the one before it. The Pell sequence begins **0, 1, 2, 5, 12, 29, 70, 169**.

The term at index 6 is 70. Some of that 70 comes from smaller indices. In particular, the factors at indices 2 and 3 are 2 and 5. Removing them gives $70/(2\cdot5)=7$. This is the primitive factor at index 6.

In general, $P_n=\prod_{d\mid n}L_d$ for $n\ge1$. **For which indices greater than one is the primitive factor $L_n$ a perfect square?** The paper proposes that the only answers are $7$ and $30$.

Guo and Tao [connect this question to domino tilings](https://arxiv.org/abs/2605.28195v1). For $n>2$, a product arising in the recurrence for tiling counts has square $L_n$. This makes the square test a way to decide when that product is an integer. Further questions about the recurrence remain separate.

## Reproduce the two finite steps

Run these commands from the repository root with Python 3.10 or later, using the standard library and leaving assertions enabled.

~~~sh
python3 paper/anc/check-basics.py
python3 paper/anc/check-sparse.py --short
~~~

| Where | What the program checks | Expected result |
|---|---|---|
| Section 3 | Two ways of calculating the same sign | 7,328 comparisons |
| Appendix A | Initial residue classes and their lifts | 26 starting implications, 1,326 stages, minimum modulus of 354 bits |

The programs check finite parts of the argument. Assessing why the reductions cover all indices requires reading the proof.

## Read and review

- [Read the illustrated introduction online](https://iandoxsee.github.io/primitive-pell-squares/) or open [index.html](index.html) after downloading it. The illustrated introduction, equations, tiling diagrams and downloadable paper work offline. The [website folder](website/) contains the editable source and build instructions.

- [Source package](arxiv-source.zip) contains the paper and both checks. The [metadata](arxiv-metadata.txt) are separate. No arXiv posting is implied.
- [Internal audit](research/pell-audit.md) records attempted counterexamples and additional tests. [Literature comparison](research/pell-literature.md) distinguishes the papers consulted in full from indexed summaries.
- [Earlier investigations](research/README.md) preserve the path to the argument, including superseded approaches. The broader [tiling investigations](https://github.com/iandoxsee/polygon-tilings) remain in their original repository.

To typeset the paper, run `pdflatex -no-shell-escape main.tex` in `paper/` until references stabilize. The bibliography is included. Run `python3 package.py` from the repository root to regenerate the source ZIP.

**Status and AI disclosure.** This is a proposed proof awaiting external review. Ian Doxsee used **Astra 6.3** extensively in the mathematics, proof development, counterexample searches, code, internal review and writing. The manuscript describes the assistance on page 22. Corrections and independent checks are welcome.
