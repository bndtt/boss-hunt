"""How a model is written into src/client/fx/meshes, and the only reader of those files outside the game.

A mesh on its own is a blob: <HHH vertices, triangles, colours; palette u8 x3; vertices i16 x3; corners u16 x3; a palette index
u8 per corner. Files used to hold one base64 blob per row. Now a file holds `pack = 1` and one `data`: the blobs of all its rows,
each rearranged so that neighbours resemble each other, in one Zstd frame. src/client/fx/MeshPack.luau undoes the rearranging:
both sides must change together, under a new number.
"""
import base64
import re
import struct
from compression import zstd
from pathlib import Path
from typing import NamedTuple

import numpy as np

MESHES = Path(__file__).resolve().parent.parent / "src/client/fx/meshes"
PACK = 1
# Roblox takes 199,999 letters in one script
ROOM = 190_000
LIMIT = 199_999
# the tools and Locked.server.luau know Name and Name_2 to Name_9
FILES = 9

ROW = re.compile(r'\{ "([^"]+)", "(\w)", ((?:-?[\d.]+, ){5}-?[\d.]+)(?:, "([A-Za-z0-9+/=]+)")? \}')
SEG = re.compile(r'\{ "([^"]+)", (?:"([^"]+)"|false), (-?[\d.]+), (-?[\d.]+), (-?[\d.]+) \}')
DATA = re.compile(r'^\tdata = "([A-Za-z0-9+/=]+)",$', re.M)


class Row(NamedTuple):
    seg: str
    mat: str
    numbers: str
    blob: bytes

    @property
    def center(self):
        return np.array([float(n) for n in self.numbers.split(", ")[:3]])

    @property
    def size(self):
        return np.array([float(n) for n in self.numbers.split(", ")[3:]])


def geometry(blob):
    """palette (n, 3) u8, vertices (n, 3) i16 from -32000 to 32000, corners (n, 3) u16, palette index per corner (n, 3) u8"""
    nv, nf, np_ = struct.unpack_from("<3H", blob)
    at = 6 + np_ * 3
    return (
        np.frombuffer(blob, "u1", np_ * 3, 6).reshape(-1, 3),
        np.frombuffer(blob, "<i2", nv * 3, at).reshape(-1, 3),
        np.frombuffer(blob, "<u2", nf * 3, at + nv * 6).reshape(-1, 3),
        np.frombuffer(blob, "u1", nf * 3, at + nv * 6 + nf * 6).reshape(-1, 3),
    )


def _planes(steps):
    # zigzag, so that small steps down are small numbers too; then all low bytes before all high ones
    z = ((steps << 1) ^ (steps >> 15)).astype("<u2")
    return z.reshape(-1).view("u1").reshape(-1, 2).T.tobytes()


def _steps(raw, at, count):
    b = np.frombuffer(raw, "u1", count * 2, at).astype(np.int32)
    z = b[:count] | b[count:] << 8
    return (z >> 1) ^ -(z & 1)


def _short(a):
    return ((a + 32768) & 0xFFFF) - 32768


def _colour_steps(corners, colours):
    """Each corner against the colour its vertex had last, or, for a new vertex, against the corner before."""
    last, before, out = {}, 0, bytearray()
    for v, c in zip(corners.ravel().tolist(), colours.ravel().tolist()):
        out.append((c - last.get(v, before)) & 255)
        last[v] = before = c
    return np.frombuffer(bytes(out), "u1").reshape(-1, 3).T.tobytes()


def rearrange(blob):
    pal, v, f, c = geometry(blob)
    v, f = v.astype(np.int32), f.astype(np.int32)
    first = np.diff(f[:, 0], prepend=0)
    return b"".join((
        blob[:6],
        np.diff(pal.astype(np.int32), axis=0, prepend=0).astype("u1").T.tobytes(),
        *(_planes(_short(np.diff(v[:, axis], prepend=0))) for axis in range(3)),
        _planes(_short(np.concatenate([first, f[:, 1] - f[:, 0], f[:, 2] - f[:, 0]]))),
        _colour_steps(f, c),
    ))


def restore(raw, at):
    """The blob whose rearranged form starts at this place, and where the next one starts."""
    nv, nf, np_ = struct.unpack_from("<3H", raw, at)
    head, at = raw[at : at + 6], at + 6
    pal = np.cumsum(np.frombuffer(raw, "u1", np_ * 3, at).reshape(3, -1), axis=1, dtype="u1").T
    at += np_ * 3
    v = np.empty((nv, 3), "<i2")
    for axis in range(3):
        v[:, axis] = _short(np.cumsum(_steps(raw, at, nv)))
        at += nv * 2
    steps = _steps(raw, at, nf * 3).reshape(3, -1)
    at += nf * 6
    first = np.cumsum(steps[0])
    f = (np.stack([first, first + steps[1], first + steps[2]], 1) & 0xFFFF).astype("<u2")
    last, before, c = {}, 0, bytearray()
    for corner, step in zip(f.ravel().tolist(), np.frombuffer(raw, "u1", nf * 3, at).reshape(3, -1).T.ravel().tolist()):
        before = last[corner] = (last.get(corner, before) + step) & 255
        c.append(before)
    return head + pal.tobytes() + v.tobytes() + f.tobytes() + bytes(c), at + nf * 3


def encode(blobs):
    raw = b"".join(map(rearrange, blobs))
    frame = zstd.compress(raw, 19)
    # Roblox refuses a frame that does not say how large its content is
    assert zstd.get_frame_info(frame).decompressed_size == len(raw)
    return base64.b64encode(frame).decode()


def decode(text, count):
    raw, at, blobs = zstd.decompress(base64.b64decode(text)), 0, []
    for _ in range(count):
        blob, at = restore(raw, at)
        blobs.append(blob)
    assert at == len(raw), f"{count} meshes end at {at} of {len(raw)} bytes"
    return blobs


def packed(text):
    m = re.search(r"^\tpack = (\d+),$", text, re.M)
    assert not m or int(m[1]) == PACK, f"pack = {m[1]}, but this copy of tools/meshpack.py only knows {PACK}"
    return bool(m)


def rows(text):
    """The meshes of one file, whichever way it is written."""
    found = ROW.findall(text)
    if packed(text):
        blobs = decode(DATA.search(text)[1], len(found))
    else:
        blobs = [base64.b64decode(data) for *_, data in found]
    return [Row(seg, mat, numbers, blob) for (seg, mat, numbers, _), blob in zip(found, blobs)]


def files(name, folder=MESHES):
    return [folder / f"{name}.luau", *sorted(folder.glob(f"{name}_[0-9].luau"))]


def load(name, folder=MESHES):
    """All meshes of a model, in the order in which the game makes them."""
    return [row for f in files(name, folder) for row in rows(f.read_text())]


def with_names(text, name):
    """A file as it was before packing, with name(0), name(1) ... in place of the data, for tools that run the game's own code."""
    count = iter(range(10**6))
    text = ROW.sub(lambda m: f'{{ "{m[1]}", "{m[2]}", {m[3]}, "{name(next(count))}" }}', text)
    return re.sub(r'^\t(pack = \d+|data = "[^"]*"),\n', "", text, flags=re.M)


def write(name, segs, meshes, folder=MESHES):
    """segs = the finished lines of the list `segs`, meshes = Rows. Returns the texts written."""
    parts, used = [[]], 0
    for row in meshes:
        # together they get smaller than one by one, so this never packs too much into a file
        need = len(encode([row.blob])) + len(row.seg) + len(row.numbers) + 16
        if parts[-1] and used + need > ROOM:
            parts.append([])
            used = 0
        parts[-1].append(row)
        used += need
    assert len(parts) <= FILES, f"{name} needs {len(parts)} files; the tools read {FILES}. Make it lighter."
    texts = []
    for i, part in enumerate(parts):
        blobs = [row.blob for row in part]
        data = encode(blobs)
        assert decode(data, len(blobs)) == blobs, f"{name}: packing changed a mesh"
        lines = ["return {"]
        if i == 0:
            lines += ["\tsegs = {", *segs, "\t},"]
        lines += ["\tmeshes = {", *(f'\t\t{{ "{r.seg}", "{r.mat}", {r.numbers} }},' for r in part), "\t},"]
        if i == 0:
            lines.append(f"\tparts = {len(parts)},")
        lines += [f"\tpack = {PACK},", f'\tdata = "{data}",', "}", ""]
        texts.append("\n".join(lines))
        assert len(texts[-1]) <= LIMIT, f"{name}: {len(texts[-1]):,} letters in one file"
    # not name*: writing Scarab would delete ScarabSickle
    for old in files(name, folder):
        old.unlink(missing_ok=True)
    for i, text in enumerate(texts, 1):
        (folder / (f"{name}.luau" if i == 1 else f"{name}_{i}.luau")).write_text(text)
    return texts
