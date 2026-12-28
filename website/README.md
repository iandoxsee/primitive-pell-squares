# Project page

Open the repository’s [index.html](../index.html) in a browser. It is a single, portable file that includes the CSS, all nine SVG images and the manuscript PDF. External references and GitHub links need an internet connection.

Edit the HTML, stylesheet or illustrations in this folder. Run `python3 website/build.py` from the repository root after changing the page or the PDF. The builder uses only the Python standard library. Commit the rebuilt root file with your changes.

To regenerate the drawings and typeset formulas, run `python3 figures.py` here with PyMuPDF and pdfLaTeX installed. The script calculates primitive parts up to index 30 and enumerates all tilings of a two-by-five board. Those examples illustrate the question. For the two finite steps that enter the proof, use the [manuscript programs](../paper/anc).
