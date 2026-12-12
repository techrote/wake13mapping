# Mothscreen · native bobbin outline versus 3D camera trials

Exact [editable model](https://github.com/techrote/wake13mapping/commit/5a7d10ed5e058647ebd18da89605212b6583a5fe) Blender blob `ba655372cbaaa4d7861e92eeeb1e3c5417441c36`; [native trace](https://github.com/techrote/wake13mapping/commit/5f0246a8ad1e6be2202671488746177a36a8ebd4) blob `721747493d432da92c6720ca142020f2a8f5c8fa`, 144×69 at (970,448) in the original plate. Isolate the movable porcelain only; render four original-scale perspective positions from z=.10–.28 m in Blender 4.3.2, then fit equal width (66 px) and search translation only. Best silhouette IoU **.8079** at z=.10 m with (0,−2) px offset. Others .7975–.8006. Render outline is 53–54 px tall against 47 px in the original. This suggests a depth/profile difference, not sufficient grounds for camera calibration. The [new same-room close-up](https://github.com/techrote/wake13mapping/commit/d7f8d1d86fb179e28247195834444960556ec445) is separate perspective reference only. No whole-object remesh or shift, cast-shadow or fixed saddle fit claimed.

[Best fit overlay](overlay-0.png) · [higher camera](overlay-3.png): white overlap, orange actual trace only, cyan geometry only. Next adjust rim-to-waist profile by approximately 6 px projected height while preserving width/pivot, then repeat with the two saddle lips as independent witnesses. [Render script](test_pitch.py) · [fit script](compare.py) · [metrics](qc.json).

- `test_pitch.py`: `ef3ac22735cae2ee67bd52b36c475d6813c6d698`
- `compare.py`: `bb29a8ea0419e34add24743eac9e3d97a6e0b491`
- `qc.json`: `94c4cbd7ff23ea3baa36a8318e58123e7328e828`
- `overlay-0.png`: `c2c5cb5afc9c99ce9331b87faeb6e18add20e688`
- `overlay-3.png`: `cff77fc0e0bad4bce09c2a12c5c5a3c88ad622d3`
