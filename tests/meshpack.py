"""Used by tests/meshpack.sh. Checks every mesh file, then hands models to tests/meshpack.luau: the packed files as they are, the
same models in the old form, and what the frames contain, because the standalone Luau has no Zstd."""
import base64
import re
import struct
import subprocess
import sys
import tempfile
from compression import zstd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import meshpack

b64 = lambda b: base64.b64encode(b).decode()


def check(path):
    """The triangles of a file's meshes, or what is wrong with the file."""
    text = path.read_text()
    if not meshpack.packed(text):
        return "is in the old form: run python3 tools/repack.py"
    if len(text) > meshpack.LIMIT:
        return f"has {len(text):,} letters, Roblox takes {meshpack.LIMIT:,}"
    frame = base64.b64decode(meshpack.DATA.search(text)[1])
    raw = zstd.decompress(frame)
    if zstd.get_frame_info(frame).decompressed_size != len(raw):
        return "has a frame without its size, which Roblox refuses"
    at, triangles = 0, []
    while at < len(raw):
        nv, nf, colours = struct.unpack_from("<3H", raw, at)
        at += 6 + nv * 6 + nf * 9 + colours * 3
        triangles.append(nf)
    if at != len(raw) or len(triangles) != len(meshpack.ROW.findall(text)):
        return f"holds {len(triangles)} meshes that end at {at} of {len(raw)} bytes"
    return triangles


def handed(stems, everything):
    yield "return {"
    for stem in stems:
        text = (meshpack.MESHES / f"{stem}.luau").read_text()
        frame = base64.b64decode(meshpack.DATA.search(text)[1])
        blobs = [b64(row.blob) for row in meshpack.rows(text)]
        yield f'{{ name = "{stem}", frame = "{b64(frame)}", raw = "{b64(zstd.decompress(frame))}", blobs = {{'
        yield from (f'"{blob}",' for blob in blobs)
        yield "}, " + ("" if everything else f"packed = [=[{text}]=], old = [=[{meshpack.with_names(text, blobs.__getitem__)}]=]") + " },"
    yield "}"


def main():
    everything = sys.argv[1:] == ["all"]
    found = {p.stem: check(p) for p in sorted(meshpack.MESHES.glob("*.luau"))}
    problems = [f"{stem} {what}" for stem, what in found.items() if isinstance(what, str)]
    if problems:
        sys.exit("\n".join(problems[:20] + [f"{len(problems)} mesh files are wrong"]))
    stems = list(found)
    if not everything:
        models = sorted({re.sub(r"_\d$", "", s) for s in stems}, key=lambda n: max(max(found[p.stem]) for p in meshpack.files(n)))
        stems = [p.stem for n in models[:2] + models[-3:] for p in meshpack.files(n)]
    (ROOT / ".tmp").mkdir(exist_ok=True)
    meshes = 0
    for i in range(0, len(stems), 40):
        with tempfile.TemporaryDirectory(prefix="meshpack.", dir=ROOT / ".tmp") as folder:
            (Path(folder) / "sources.luau").write_text("\n".join(handed(stems[i : i + 40], everything)))
            for name in ("Mesh", "MeshPack"):
                (Path(folder) / f"sources_{name}.luau").write_text(f"return [==[\n{(ROOT / f'src/client/fx/{name}.luau').read_text()}]==]")
            run = subprocess.run(
                [ROOT / "tools/bin/luau", "tests/meshpack.luau", "-a", f"../.tmp/{Path(folder).name}/sources"],
                cwd=ROOT, capture_output=True, text=True,
            )
        if run.returncode:
            sys.exit(run.stdout[-2000:] + run.stderr[-2000:])
        meshes += int(run.stdout.split()[0])
        note = run.stdout.partition("\n")[2].strip()
    print(f"{len(found)} files well formed; {meshes} meshes of {len(stems)} files unpacked to the same bytes{'' if everything else '; ' + note}")


if __name__ == "__main__":
    main()
