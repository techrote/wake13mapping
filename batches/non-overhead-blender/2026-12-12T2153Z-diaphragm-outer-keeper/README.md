# DL-01 Diaphragm · widened outer keeper faces

[Editable native Blend](diaphragm-outer-keeper.blend) · [inspection contact sheet](inspection.jpg) · [transparent profile](outer-profile.png). The contact sheet compares identical profile cameras at top (donor left, new right), then the front seated and profile raised witnesses below. The silhouette change is deliberately small and local to the two cast shoes. No change to the seat, undercut depth, movable key, pivot or backing plate.

Based on the [actual source folder](https://github.com/techrote/wake13mapping/tree/fecafe0cd48391d2461b8978c260ec49d415989d/batches/non-overhead-blender/2026-12-12T2053Z-diaphragm-profile-refit), native blend blob `6c86cbe6a393d7168acb7ad917725c5715b80424`. The [near keeper profile art](https://github.com/techrote/wake13mapping/commit/9880c2ceb3f42e92825f5794ef99c80a36fc96ad) is an aesthetic cue for a broader face and taller horn; not an exact depth or dimension source. Authored outboard width rises from 33 to 38 mm (5 mm outward on each shoe), and the outer corner of each crown rises 4 mm; the inboard silhouette/contact vertices are unchanged. +Z up, −Y out.

[Mesh sweep](qc.json) has exactly the donor's sampled outcomes: seated does not intersect, direct pull intersects in 66/81 positions, and 46 mm lift followed by 80 mm pull clears all 127 positions at 1 mm intervals, **only** against the fixed shoes and mounting plate. Not continuous swept volume or game validation. Both 16-vertex closed cast meshes reopened with positive signed volume and no linked data ([reopen](reopen.json)). Native renders use 720×540 RGBA; [alpha counts](alpha.json) record exact zeros and solid pixels. Hidden dimensions are authored hypotheses, not calibrated to art.

Reproduce by naming the donor `source.blend` and running `blender -b source.blend --python-exit-code 1 -P outer.py`, then `blender -b diaphragm-outer-keeper.blend --python-exit-code 1 -P reopen.py`. Next: compare the requested close-up camera with the authored room plan before making any calibrated fit claim. No episode, game, or GLB files changed.

## Output blobs
- `diaphragm-outer-keeper.blend`: `a8a9d28bf4f533e15c428e44ad9c442ca321410e`
- `inspection.jpg`: `d29deb6ca21e91e68c950ef051e7c018e0b38971`
- `outer.py`: `deb991ca1cef453334155a5cfce93ae9aa52846e`
- `reopen.py`: `c9bcea94dd7a1107bc5ab2ee2a393a29af67331c`
- `qc.json`: `ce27dae85ccdc5de914df72f66e489940273ac35`
- `reopen.json`: `5869a2cfbcc84105e0814bd46b518b511fcc7d59`
- `alpha.json`: `bbc1ded99b768f2411c8e9a99a852be3f926d9be`
- `outer-profile.png`: `4931dae606721b18482cc57050388ed2da42107a`
