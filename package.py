"""Create a reproducible arXiv source archive with the two proof programs."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
members = ("main.tex", "anc/check-basics.py", "anc/check-sparse.py")
with ZipFile(root / "arxiv-source.zip", "w") as archive:
    for name in members:
        entry = ZipInfo(name)
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, (root / "paper" / name).read_bytes(), ZIP_DEFLATED)

