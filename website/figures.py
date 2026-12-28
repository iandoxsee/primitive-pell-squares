"""Generate the diagrams and accessible equation assets for the static page.
Run in this folder with pdfLaTeX and PyMuPDF installed."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import fitz
from math import prod, isqrt

root = Path('.')
root.mkdir(exist_ok=True)
ink = "#142948"
blue = "#2754c7"
red = "#c74c28"
def svg(filename,w,h,content):
    (root/filename).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">\n'+content+'</svg>\n')

p = [0,1]
for i in range(2,31):
    p.append(2*p[-1]+p[-2])
part = [0]
for n in range(1,31):
    d=prod(part[i] for i in range(1,n) if n%i==0)
    assert p[n]%d==0
    part.append(p[n]//d)
assert [n for n in range(2,31) if isqrt(part[n])**2==part[n]]==[7,30]
def grid(n,x,y,c):
    k=isqrt(part[n])
    return ''.join(f'<rect x="{x+i*10}" y="{y+j*10}" width="8.8" height="8.8" rx=".9" fill="{c}"/>\n' for i in range(k) for j in range(k))
# Same scale for both arrays. The horizontal dimension lines count the cells.
a=''
for n,x,y,c in [(7,10,217,red),(30,196,37,blue)]:
    k=isqrt(part[n])
    a+=grid(n,x,y,c)
    a+=f'<path stroke="{c}" stroke-width="1.4" d="M{x} {y-7}v-8h{k*10-1}v8" fill="none"/>'
    a+=f'<text x="{x+k*5}" y="{y-22}" text-anchor="middle" fill="{c}" font-family="Arial,sans-serif" font-weight="bold" font-size="19">{k}</text>'
    a+=f'<text x="{x+k*5}" y="382" text-anchor="middle" fill="{c}" font-family="Georgia,serif" font-size="26">{part[n]} = {k}²</text>'
    a+=f'<text x="{x+k*5}" y="409" text-anchor="middle" fill="{ink}" letter-spacing="1.7" font-family="Arial,sans-serif" font-size="14">INDEX {n}</text>'
svg('squares.svg',516,416,a)
def boards(n):
    if not n:
        yield []
    if n>=1:
        for b in boards(n-1): yield [1]+b
    if n>=2:
        for b in boards(n-2): yield [2]+b
patterns=list(boards(5))
assert len(patterns)==8
for row in [0,1]:
    a=''
    for i,pattern in enumerate(patterns[row*4:row*4+4]):
        x=0
        y=(i//2)*90
        for j in pattern:
            for dy in range(j):
                color=blue if j==1 else red
                u=x+180*(i%2)
                a+=f'<rect x="{u+1}" y="{y+dy*60//j+1}" width="{j*30-2}" height="{60//j-2}" rx="3" fill="{color}"/>\n'
                cx,cy=u+j*15,y+dy*60//j+30//j
                a+=f'<circle cx="{cx}" cy="{cy}" r="2" fill="white" opacity=".76"/>\n'
            x+=j*30
        assert x==150
    svg(f'tilings{row}.svg',330,150,a)
eqs={'recurrence':r'P_{n+2}=2P_{n+1}+P_n',
     'divisors':r'P_n=\prod_{d\mid n}L_d',
     'six':r'L_6=\frac{P_6}{L_1 L_2 L_3}=\frac{70}{1\cdot2\cdot5}=7',
     'thirty':r'L_{30}=\frac{275807}{7\cdot41}=961=31^2',
     'mode':r'R_n^2=L_n\qquad(n>2)',
     'claim':r'L_n\ \text{is a square}\ \Longleftrightarrow\ n\in\{7,30\}'}
with TemporaryDirectory() as td:
    for name,formula in eqs.items():
        tex=r'\documentclass[border=1pt]{standalone}\usepackage{amsmath,amssymb,lmodern,xcolor}\begin{document}\color[HTML]{142948}$\displaystyle '+formula+r'$\end{document}'
        Path(td,'f.tex').write_text(tex)
        run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=batchmode','f.tex'],cwd=td,check=True, capture_output=True)
        with fitz.open(Path(td,'f.pdf')) as doc:
            (root/(name+'.svg')).write_text(doc[0].get_svg_image(text_as_path=True))

