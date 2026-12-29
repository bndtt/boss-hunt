"""Reads the mesh data the game uses (src/client/fx/meshes) back into points, faces and colours."""
from pathlib import Path

import numpy as np

import meshpack

ROOT = Path(__file__).resolve().parent.parent
MESHES = meshpack.MESHES


def load(name):
    parents = {seg: parent or None for seg, parent, *_ in meshpack.SEG.findall(meshpack.files(name)[0].read_text())}
    parts = []
    for row in meshpack.load(name):
        pal, v, f, c = meshpack.geometry(row.blob)
        v = v.astype(float)
        low, high = v.min(0), v.max(0)
        v = (v - (low + high) / 2) / np.maximum(high - low, 1) * row.size + row.center
        parts.append((row.seg, row.mat, v, f, pal[c].mean(1)))
    return parents, parts
