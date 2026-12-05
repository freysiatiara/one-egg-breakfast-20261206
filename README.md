# One Egg, One Legendary Breakfast

[![One Egg, One Legendary Breakfast](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![Rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/freysiatiara/one-egg-breakfast-20261206/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![Reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/freysiatiara/one-egg-breakfast-20261206/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

One legendary breakfast made from a single egg and whatever was already in the kitchen: one peeled boiled egg, fried fish, carrot sticks and potato wedges, packed in a divided lunchbox.

The entry is one photograph — [Freysia's real breakfast](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22), unaltered. `main.py` (stdlib only) copies the shipped photo byte-for-byte to `/output/entry.png`.

## Files

- `main.py` — entrypoint: reads `breakfast.png` next to itself, verifies the PNG magic bytes, writes it to `$MAKEFUN_OUTPUT_DIR/entry.png` (fallback `/output/entry.png`) with mode 0644.
- `breakfast.png` — the photograph (data supplied by the entrant, not code): PNG 302x543, 201,612 bytes.
- `STATUS.md` — dish notes and verification results.
