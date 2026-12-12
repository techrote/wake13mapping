# DL-01 · one-piece keeper shoes and thicker crescent
Continues the [editable lift-before-pull study](https://github.com/techrote/wake13mapping/commit/53f32866807c4d61b8b778397a3d4af79f57998c), native blend blob `ff338fad01dfcf4045b933deb4df160f926b8298`, against the [near keeper profile concept](https://github.com/techrote/wake13mapping/commit/9880c2ceb3f42e92825f5794ef99c80a36fc96ad), 1672×941 blob `5e7f97a95d5b5decc4fbca399c41ffc20045c563`. Reference used by visual inspection only. Profile concept suggests a cast shoe instead of two stuck-together boxes and a heavier bronze sidewall; the renderer remains an approximate, not calibrated camera match.

[Editable native](diaphragm-profile-refit.blend) · [transparent front](seated-refit.png) · [profile](profile-refit.png) · [lifted/pulled, same profile](raised-refit.png) · [before/after inspection](inspection.jpg). Both fixed keeper shoes are closed extruded Y/Z sections, not overlapping boxes. The crescent front is deepened 6.5–8 mm while retaining the back surface, root pivot, five moving parts, and gauge. +Z up and −Y out. Depth and clearance are authored assumptions. Same-camera top row is baseline then revised; bottom is front seated then alternate raised.

[Evaluated geometry sweep](qc.json) at 1 mm increments: seated passes; direct pull intersects in 66/81 positions (baseline 59/81); 46 mm lift then 80 mm pull clears in all 127 samples against fixed shoes and plate. No continuous swept-volume, full assembly clearance, fit to the image, or gameplay claim. Blender 4.3.2 [reopen](reopen.json) verified three closed positive-volume edited meshes and no external links. Each 720×540 render includes exact zero alpha and opaque subject pixels ([counts](alpha.json)). Procedural materials retained and no GLB. Remaining visual discrepancy: profile reference has a wider keeper face and a taller-looking horn; refine contact silhouettes independently before changing undercut dimensions.

Reproduce with pinned blend named `source.blend`: `blender -b source.blend --python-exit-code 1 -P refit.py`, then reopen with [check.py](check.py). No scene/runtime integration.

- `diaphragm-profile-refit.blend`: `6c86cbe6a393d7168acb7ad917725c5715b80424`
- `refit.py`: `c3b31e41ba500ed8a2b258f9db0b3681d84dfb38`
- `check.py`: `a599307fca043ef72f3cdac949eedc29460b8f2e`
- `qc.json`: `9a978165b5364a2002d43c39ba0f3b5d6d7879fd`
- `reopen.json`: `b7ab40954f691862329420480f78a38765e644c1`
- `alpha.json`: `1e33362f20e41258ac9935240a9e258efd2befc2`
- `inspection.jpg`: `c54db4592ba3f6beb74669dc4e2445a1cc4d253a`
- `profile-refit.png`: `7fa143b048aa5c575ee28ca9ba6210d6b4fccc28`
- `seated-refit.png`: `a1b86de39a4e7b1434c1f034e45468462d021ce0`
- `raised-refit.png`: `5cecd445be6bec5ce5356031aaf9e062375143b7`
