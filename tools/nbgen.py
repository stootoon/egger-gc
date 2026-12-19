"""Shared helpers for the notebook generators (tools/make_nb_*.py)."""
import nbformat as nbf, textwrap, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "notebooks"
SETUP = '''\
import sys, pathlib
sys.path.insert(0, str(pathlib.Path.cwd().parent))
import numpy as np, matplotlib.pyplot as plt
import gcmodel as gc
from gcmodel import analysis as an, channels as ch, release
from gcmodel.analysis import C, SERIES, SEQ
an.style()
'''
class NB:
    def __init__(self, name):
        self.name = name; self.cells = []
    def md(self, s):
        self.cells.append(nbf.v4.new_markdown_cell(textwrap.dedent(s).strip())); return self
    def code(self, s):
        self.cells.append(nbf.v4.new_code_cell(textwrap.dedent(s).strip())); return self
    def save(self):
        nb = nbf.v4.new_notebook(cells=self.cells)
        nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
        nbf.write(nb, OUT / f"{self.name}.ipynb"); print("wrote", self.name)
