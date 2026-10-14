"""Tiny helper: build a .ipynb from a list of (kind, source) pairs."""

import json
from pathlib import Path


def md(text):
    return ("markdown", text)


def code(text):
    return ("code", text)


def write_notebook(path, cells, *, kernel="Python 3"):
    out = []
    for kind, src in cells:
        lines = src.strip("\n").split("\n")
        source = [l + "\n" for l in lines[:-1]] + [lines[-1]] if lines else []
        if kind == "markdown":
            out.append({"cell_type": "markdown", "metadata": {}, "source": source})
        else:
            out.append({"cell_type": "code", "execution_count": None, "metadata": {},
                        "outputs": [], "source": source})
    nb = {
        "cells": out,
        "metadata": {
            "kernelspec": {"display_name": kernel, "language": "python",
                           "name": "python3"},
            "language_info": {"name": "python", "version": "3.10"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    Path(path).write_text(json.dumps(nb, indent=1, ensure_ascii=False))
    return len(out)
