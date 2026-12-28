"""Typeset pell-manuscript.md using Pandoc and XeLaTeX. Run from dominoes/."""
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

source = Path("pell-manuscript.md").read_text(encoding="utf-8")
base = "https://github.com/iandoxsee/polygon-tilings/blob/main/dominoes/"
source = re.sub(r"\]\((?!https?://)", "]("+base, source)
title, source = source.split("\n",1)
header = r"""
\usepackage{fancyhdr}
\definecolor{ink}{HTML}{16354A}
\definecolor{teal}{HTML}{006560}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\textcolor{ink}{DOMINO TILINGS \quad / \quad Primitive Pell squares}}
\fancyhead[R]{\small\textcolor{teal}{Research draft}}
\fancyfoot[C]{\small\thepage}
\setlength{\headheight}{15pt}
\setlength{\emergencystretch}{2.5em}
\widowpenalty=10000
\clubpenalty=10000
\raggedbottom
"""
source = re.sub(r"(?m)^## ",r"# ",source)
source = re.sub(r"(?m)^### ",r"## ",source)
source = re.sub(r"(?m)^\*\*Ian Doxsee.*$","",source)
source = (r"""\begin{flushleft}
{\large\color{teal}\textsf{NUMBER THEORY \quad / \quad Research manuscript}}\par
\vspace{9pt}
{\LARGE\color{ink}\bfseries """+title[2:]+r"""\par}
\vspace{8pt}
Ian Doxsee \quad $\cdot$ \quad with extensive assistance from Astra
\end{flushleft}
\thispagestyle{plain}

"""+source)
with TemporaryDirectory() as folder:
    path = Path(folder)
    (path/"style.tex").write_text(header)
    subprocess.run(["pandoc","--from=markdown+tex_math_dollars-smart","--to=latex","-s",
                    "--top-level-division=section","-V","geometry:margin=0.93in",
                    "-V","fontsize=10pt","-V","colorlinks=true","-V","urlcolor=teal",
                    "-V","papersize=a4","-H",str(path/"style.tex"),"-o",str(path/"paper.tex")],
                   input=source,text=True,check=True)
    for _ in range(2):
        proc = subprocess.run(["xelatex","-halt-on-error","-interaction=nonstopmode","paper.tex"],
                              cwd=path,capture_output=True,text=True)
        if proc.returncode:
            print(proc.stdout[-2500:])
            proc.check_returncode()
    for line in proc.stdout.splitlines():
        if any(x in line for x in ("Overfull","Missing character","Warning")):
            print(line)
    Path("pell-manuscript.pdf").write_bytes((path/"paper.pdf").read_bytes())
