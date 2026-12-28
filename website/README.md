# Project website

[Read the illustrated introduction](https://primitive-pell-squares.ian-doxsee.chatgpt.site)

Open `index.html` locally with this directory inside the repository. It uses static HTML, CSS and SVG, with no remote scripts, analytics or font dependencies. The PDF link points to the paper in the parent directory. The hosted copy uses the identical PDF at `paper.pdf` alongside the page.

To regenerate the drawings and typeset formulas, run `python3 figures.py` here with PyMuPDF and pdfLaTeX installed. The script calculates primitive parts up to index 30 and enumerates all tilings of a two-by-five board. Those examples illustrate the question. For the two finite steps that enter the proof, use the [manuscript programs](../paper/anc).
