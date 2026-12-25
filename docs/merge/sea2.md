# sea2: Shark Guard, Tide Kraken, Sea Dragon King

IN PROGRESS: see the last commit messages for what is already looked at.

- `assets/blender/creatures_underwater2.py` builds all three (`-- look <name>` = pictures only). Pictures: `assets/preview/<name>.png`, `_front`, `_back`, `_face`.
- `Creatures.luau`: one `INFO` line and one `MOVES` block each. `Preload.client.luau`: a second `Mesh.preload` line after `FxReady`, so the start does not wait for a closed region.
