"""Bundle the project introduction and paper as a portable index.html."""
from base64 import b64encode
from pathlib import Path
import re

source = Path(__file__).resolve().parent
root = source.parent
pdf = root / "primitive-pell-squares.pdf"


def data_uri(path, media_type):
    data = b64encode(path.read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{data}"


def embed_svg(match):
    return 'src="' + data_uri(source / match[1], "image/svg+xml") + '"'


html = (source / "index.html").read_text(encoding="utf-8")
styles = (source / "style.css").read_text(encoding="utf-8")
html = html.replace('<link rel="stylesheet" href="style.css">', f"<style>\n{styles}</style>")
html = re.sub(r'src="([a-z0-9-]+\.svg)"', embed_svg, html)
pdf_link = f'href="../{pdf.name}"'
if html.count(pdf_link) != 2:
    raise ValueError("Expected one paper link in the introduction and one in the footer")
html = html.replace(
    pdf_link + ">Read the paper",
    f'id="paper" download="{pdf.name}" href="{data_uri(pdf, "application/pdf")}">Download paper',
)
html = html.replace(pdf_link + ">Manuscript (PDF)", 'href="#paper">Back to the PDF download')
if pdf_link in html or 'src="data:image/svg+xml;' not in html:
    raise ValueError("The template changed. Check the embedded assets.")
(root / "index.html").write_text(html, encoding="utf-8")
