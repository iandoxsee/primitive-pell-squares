"""Run the finite proof checks, and optionally additional diagnostics.
Usage: python3 check-pell-classification.py [--extra]
Requires Python 3.10+, SymPy, and g++ with C++17 support.
"""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extra",action="store_true",help="also run the example checks")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    def run(*command):
        print("+",*command,flush=True)
        subprocess.run(command,cwd=directory,check=True)

    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    with tempfile.TemporaryDirectory() as td:
        exe = str(Path(td)/"quotients")
        run("g++","-O2","-std=c++17","pell-two-audit.cpp","-o",exe)
        run(exe)
    for test in ("symmetry","floors","matched","double-pair"):
        run(sys.executable,"pell-"+test+".py")
    print("Finite proof checks passed. This does not verify the mathematical deductions.",flush=True)
    if args.extra:
        for test in ("levels-local","dedekind","weights","bridge","pair-short","doubling","many",
                     "xsign","double-odd","four-sign","four","high-sign","high","high-replay"):
            run(sys.executable,"pell-"+test+".py")
        print("Additional checks passed.")

if __name__=="__main__":
    main()
