"""python3 tools/arrived.py: does Studio have every source file of the main folder, letter for letter? Run it after each merge.

Rojo now and then sends a large file while git is still writing it, and Studio then keeps the half (seen on 2026-12-28 with 1 to 2 of
474 mesh files). Writing the same file again doesn't help; taking it away for a moment does, and that is what this script does.
"""
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import studio

HERE = Path(__file__).resolve().parent
MAIN = Path(subprocess.check_output(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], text=True, cwd=HERE).strip()).parent
PLACES = {
    "client": "game.StarterPlayer.StarterPlayerScripts.BossHunt",
    "server": "game.ServerScriptService.BossHunt",
    "shared": "game.ReplicatedStorage.BossHunt.Shared",
}
SOURCES = """
local out, top = {}, %s
for _, item in top:GetDescendants() do
	if item:IsA("LuaSourceContainer") then
		local b, sum = buffer.fromstring(item.Source), 0
		local n = buffer.len(b)
		for i = 0, n - 4, math.max(4, n // 4000 * 4) do
			sum = (sum * 31 + buffer.readu32(b, i)) %% 4294967296
		end
		table.insert(out, `{item:GetFullName():sub(#top:GetFullName() + 2):gsub("%%.", "/")}={n},{sum}`)
	end
end
return table.concat(out, "\\n")
"""


def mark(path):
    b, total = path.read_bytes(), 0
    for i in range(0, len(b) - 3, max(4, len(b) // 4000 * 4)):
        total = (total * 31 + int.from_bytes(b[i : i + 4], "little")) % 4294967296
    return f"{len(b)},{total}"


def different(s):
    wrong, count = [], 0
    for folder, place in PLACES.items():
        there = dict(line.rsplit("=", 1) for line in str(s.lua(SOURCES % place, "Edit")).split("\n") if "=" in line)
        for path in (MAIN / "src" / folder).rglob("*.luau"):
            name = re.sub(r"(\.client|\.server)?\.luau$", "", str(path.relative_to(MAIN / "src" / folder)))
            count += 1
            if there.pop(name, None) != mark(path):
                wrong.append(path)
        wrong += [f"{folder}/{name}, only in Studio" for name in there]
    return wrong, count


with studio.Studio() as s:
    if "Edit" not in str(s.info.get("mode")):
        sys.exit("Studio is not in Edit mode")
    wrong, count = different(s)
    broken = [p for p in wrong if isinstance(p, Path)]
    if broken and len(broken) < 20:
        print("arrived broken, sending again:", *(p.stem for p in broken))
        keep = {p: p.read_bytes() for p in broken}
        try:
            for path in broken:
                path.unlink()
            time.sleep(4)
        finally:
            for path, text in keep.items():
                path.write_bytes(text)
        time.sleep(4)
        wrong, count = different(s)
    print(f"{count} files, {len(wrong)} differ in Studio", *wrong[:20], sep="\n")
    sys.exit(1 if wrong else 0)
