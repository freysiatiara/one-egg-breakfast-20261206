# STATUS — One Egg, One Legendary Breakfast

## The dish

One boiled egg (peeled, whole) + fried fish + carrot sticks + potato wedges,
packed in a divided lunchbox. One egg stretched by plain kitchen ingredients:
the fish and vegetables turn a single egg into a full, generous breakfast
plate. Photo is Freysia's real breakfast, shot from above on a green table.

## Photo facts

- Source: user-supplied `image-285045d8.png`, unaltered — no crop, no filter,
  no resize, no re-encode. It is DATA for this entry, not code.
- Format: PNG 302x543, 201,612 bytes (gate: whole PNG/JPEG, <= 1 MiB,
  <= 1024x1024 — passes on all three).
- sha256: `285045d8379e905f1db9b71be49a8e93277e2192857add94523ce97a0d6f755b`
  (copy in repo verified identical to the source).

## Program

- `main.py`, stdlib only. Locates `breakfast.png` next to itself, checks the
  PNG magic bytes, copies the bytes to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (fallback `/output/entry.png`), `os.chmod(out, 0o644)`.
- Deterministic by construction: pure byte copy, no randomness, no network,
  no clock. Verified grader-style (see below).

## Verification (grader-style, foreign cwd, `python3 -P -s`)

- Run 1 and run 2: output byte-identical to `breakfast.png`
  (same sha256 `285045d8…`), mode 0644, PNG 302x543, 201,612 bytes.
