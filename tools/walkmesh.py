"""Reads the mesh data the game uses (src/client/fx/meshes) back into points, faces and colours."""
import base64
import re
import struct
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MESHES = ROOT / "src/client/fx/meshes"


def load(name):
    parents, parts = {}, []
    files = sorted(MESHES.glob(f"{name}.luau")) + sorted(MESHES.glob(f"{name}_[0-9].luau"))
    for file in files:
        text = file.read_text()
        for seg, parent in re.findall(r'\{ "(\w+)", (false|"\w+"), [-\d.]+, [-\d.]+, [-\d.]+ \}', text):
            parents[seg] = None if parent == "false" else parent.strip('"')
        for m in re.finditer(r'\{ "(\w+)", "(\w)", ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), "([^"]+)"', text):
            data = base64.b64decode(m[9])
            nv, nf, npal = struct.unpack_from("<3H", data)
            at = 6
            pal = np.frombuffer(data, np.uint8, npal * 3, at).reshape(-1, 3)
            at += npal * 3
            v = np.frombuffer(data, "<i2", nv * 3, at).reshape(-1, 3).astype(float)
            at += nv * 6
            f = np.frombuffer(data, "<u2", nf * 3, at).reshape(-1, 3)
            at += nf * 6
            c = np.frombuffer(data, np.uint8, nf * 3, at).reshape(-1, 3)
            low, high = v.min(0), v.max(0)
            size = np.array([float(m[i]) for i in (6, 7, 8)])
            center = np.array([float(m[i]) for i in (3, 4, 5)])
            v = (v - (low + high) / 2) / np.maximum(high - low, 1) * size + center
            parts.append((m[1], m[2], v, f, pal[c].mean(1)))
    return parents, parts
