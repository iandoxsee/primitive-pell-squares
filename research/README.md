# Research history and audit

Start with the [current manuscript](../primitive-pell-squares.pdf) and [current code](../paper/anc). This directory preserves earlier arguments and internal tests. The [working draft](pell-manuscript.md) predates the LaTeX edition. Earlier notes may state narrower conclusions, refer to open steps now addressed in the paper, or use different computational ranges.

## Reading paths

| Question | Where to look |
|---|---|
| Which steps were challenged? | [Audit](pell-audit.md) and [source comparison](pell-literature.md) |
| What do the two proof programs establish? | [Sign and floor audit](review/basics-review.md) and [one-prime audit](review/sparse-review.md) |
| How does the argument handle even indices? | [Even-index audit](review/even-review.md) |
| How did the general proof develop? | [Early overview](pell-result.md) and [proof map](pell-classification.md) |
| How does the modular obstruction work? | [Projective sums and paths](pell-many.md) and [additional diagnostics](check-pell-path.py) |

These files were carried over from the [polygon-tilings snapshot](https://github.com/iandoxsee/polygon-tilings/tree/f21b7fe89d20cd3b2a373992da744d721ecbeb1c/dominoes). Links to neighboring tiling projects are pinned to that snapshot. Where historical instructions specify a `dominoes/` directory, use this directory for the Pell files. Some older programs have extra dependencies. The two programs in the current manuscript require only Python.

Astra 6.3 was used extensively throughout the project. The internal reviews include separate AI-assisted derivations. No independent external review or formal verification is claimed.
