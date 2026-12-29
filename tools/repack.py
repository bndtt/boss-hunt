#!/usr/bin/env python3
"""python3 tools/repack.py: writes the models that are still in the old form (one base64 text per mesh) in the packed one.

Run it after a rebase that brought in models of an older branch. Packed models stay as they are, so it may run any number of
times. It changes no model: every mesh is unpacked again and compared before its file is replaced.
"""
import re
import sys
from multiprocessing import Pool

import meshpack


def convert(name):
    texts = [f.read_text() for f in meshpack.files(name)]
    done = [meshpack.packed(t) for t in texts]
    parts = int(re.search(r"^\tparts = (\d+),$", texts[0], re.M)[1])
    if parts != len(texts) or len(set(done)) > 1:
        return name, None, f"{name}: says {parts} files, has {len(texts)}, {sum(done)} of them packed. Two versions got mixed: take all its files from one side."
    before = sum(map(len, texts))
    if done[0]:
        return name, before, None
    meshes = [row for t in texts for row in meshpack.rows(t)]
    lines = re.search(r"^\tsegs = \{\n(.*?)\n\t\},$", texts[0], re.M | re.S)[1].split("\n")
    # a row this script cannot read must not disappear quietly
    count = sum(len(re.findall(r'^\t\t\{ ', t, re.M)) for t in texts) - len(lines)
    if count != len(meshes):
        return name, None, f"{name}: {count} meshes, but only {len(meshes)} can be read"
    new = meshpack.write(name, lines, meshes)
    return name, (before, sum(map(len, new)), len(texts), len(new)), None


def main():
    names = {re.sub(r"_[0-9]$", "", f.stem) for f in meshpack.MESHES.glob("*.luau")}
    orphans = sorted(n for n in names if not (meshpack.MESHES / f"{n}.luau").exists())
    if orphans:
        sys.exit(f"no first file for {', '.join(orphans)}")
    with Pool(3) as pool:
        results = pool.map(convert, sorted(names), chunksize=4)
    changed = [r[1] for r in results if isinstance(r[1], tuple)]
    problems = [r[2] for r in results if r[2]]
    print(f"{len(changed)} models packed, {len(results) - len(changed) - len(problems)} were already")
    if changed:
        before, after, files, now = map(sum, zip(*changed))
        print(f"{before / 1e6:.1f} MB in {files} files -> {after / 1e6:.1f} MB in {now} files")
    if problems:
        sys.exit("\n".join(problems))


if __name__ == "__main__":
    main()
