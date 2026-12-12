# Diaphragm Landing · exact native-layer registration

**Pass at the authored origin, fail at all four one-pixel cardinal shifts.** Keep the 290×295 key and its separately positioned shadow at (1320,235) on the fixed 1672×941 plate. Composite empty backing → shadow → key; off uses backing only. No resampling or new imagery in this comparison.

- Exact donors: [lit plate](https://github.com/techrote/wake13mapping/commit/a135134df274a4920a04e845fe4e8bbf884df42a), [empty receiver](https://github.com/techrote/wake13mapping/commit/4c04bce262877c5512f89296c57a48728c74e403), [shadow-aware key](https://github.com/techrote/wake13mapping/commit/97ee4ab32c44109d40e597a7ca0f335e8d436f60), [registered shadow](https://github.com/techrote/wake13mapping/blob/776a37330a8c490cefe1cfd722eae59e67c2c84f/experiments/swap-validation/2026-12-12T1654Z-diaphragm-key-shadow-order/shadow-trial.png). Git object identities verified in [QC](qc.json).
- At (0,0), all 2,022 fixed bracket cells unchanged, opaque-key RGB exact, 901 fractional-edge pixels average 5.47/255 RGB error against the lit original. Swapping shadow above the key raises edge error to 11.28 and opaque average to 18.50.
- Shifted the key alone over a ±3 native px grid (49 trials), keeping backing and shadow pinned. All four one-pixel cardinal shifts change 1–7 guarded bracket cells and increase edge error to 13.71–16.43. Worst guard case changed 70 cells. Eight of 49 passed the bracket guard alone, not the complete acceptance check.
- No changes outside combined alpha support in any replay; source and empty backing also match exactly outside the crop. RGB backing is opaque, not a detached translucent overlay.

[Visual audit](registration.jpg): original, off, registered on; wrong order, worst guard result, +1 X. [Reproduce](alignment.py) with the four pinned PNGs as `plate.png`, `empty.png`, `key.png`, `shadow.png`. Save one shared native origin for this fixed view; retain the separately authored shadows and bracket depth if adding inspection states. No movement/animation, actual extraction, runtime or continuity between cameras was tested.

- `alignment.py`: `0428df628d70764cf48bde18a5eb33ee57b20864`
- `qc.json`: `31962c626a0136cce535ae63ae0ec406d6364e26`
- `registration.jpg`: `32332a025d6aca81e93244b1d69b3c70e82aaca2`
