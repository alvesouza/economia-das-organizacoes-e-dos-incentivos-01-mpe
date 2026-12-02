"""Verify every number of the Lecture 9 notes unit.

1. Executes, in order and in one namespace, every ```python block of L09-13-python.md (closed-form
   menu, LP brute force, exclusion, revelation-principle demo, VCG/Clarke, applications).
2. Runs the real list's checker Listas/lista-reais-lectures-01-05-solutions/check_I_L09.py, which
   asserts the exercise answers quoted in L09-09-applications (Cabral 6.10, 6.11, 6.14, 6.15,
   Muñoz-Garcia 9.8, MWG 14.C.7, 23.B.2-23.B.4, Tadelis 14.1).

Run from the repository root:  python Notas/L09/check_L09.py   (AssertionError on the first failure)
"""
import os
import re
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
os.chdir(ROOT)                                    # the note's blocks locate Listas/ from the cwd

note = (HERE / "L09-13-python.md").read_text(encoding="utf-8")
blocks = re.findall(r"```python\n(.*?)```", note, re.S)
ns = {}
for b in blocks:
    exec(compile(b, "L09-13-python.md", "exec"), ns)
print(f"-- {len(blocks)} blocks of L09-13-python.md executed")
runpy.run_path(str(ROOT / "Listas/lista-reais-lectures-01-05-solutions/check_I_L09.py"), run_name="__main__")
print("check_L09: all Lecture 9 numbers verified.")
