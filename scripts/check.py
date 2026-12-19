"""Run suites separately because their module names share a flat namespace."""
from pathlib import Path
import subprocess
import sys
import os
import tempfile

root=Path(__file__).resolve().parents[1]
for suite in ("tools","electronics","finder","formats","cad","manufacture","classic"):
    print("Checking",suite,flush=True)
    subprocess.run([sys.executable,"-m","unittest","discover","-s",suite],cwd=root,check=True)
for path in ("build07/audit.py","manufacture/cost.py"):
    subprocess.run([sys.executable,path],cwd=root,check=True)
with tempfile.TemporaryDirectory() as output:
    subprocess.run([sys.executable,"manufacture/gate.py"],cwd=root,check=True,
                   env={**os.environ,"OPENPAN_CHECK_OUT":output})
    for script in ("classic/build.py", "classic/drawing.py", "classic/fixture.py", "classic/handheld.py"):
        subprocess.run([sys.executable,script],cwd=root,check=True,
                       env={**os.environ,"OPENPAN_CHECK_OUT":output})
