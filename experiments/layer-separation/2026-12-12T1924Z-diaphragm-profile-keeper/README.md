# DL-01 · fixed near-keeper foreground layer

[Native straight-alpha layer](near-keeper.png) · [source / light / dark matte checks](edge-witness.jpg) · [exact mask](mask.py) · [figures](qc.json).

Native 365×212 RGBA at **(700,638)** on the 1672×941 [keeper profile](https://github.com/techrote/wake13mapping/blob/9880c2ceb3f42e92825f5794ef99c80a36fc96ad/batches/adjacent-scene-sets/2026-12-12T1918Z-diaphragm-keeper-profile/keeper-profile.png), source blob `5e7f97a95d5b5decc4fbca399c41ffc20045c563`. This is the **stationary foreground nose**, not the moving brass crescent or the far stop. A hand-traced silhouette on the 3× inspection was coverage-sampled at 8× back onto the native source crop. No generated RGB, rescaling of RGB, or inferred hidden geometry. The rounded top and front bevels stay with the metal; cast shadow below, the support plate and the moving key are excluded. Original photograph and other cameras untouched.

**48,820 opaque cells match source RGB byte-for-byte**, 867 carry partial coverage, 27,693 are true zero. Light and dark mattes keep the near end face and lip readable; thin source-background fringe near the wall seam is still possible. Correct depth order in this camera is backing/shadow, detached key, then fixed nose where they overlap; this is an occlusion layer, not a new portal or interactive object. Its partial edge and separate shadow have not been validated over an independently authored empty receiver. Do not paste this mask into the other view, or call it a working extraction animation. Next pin a clean backing and compare correct vs wrong order over actual overlap.

Tags: DL-01, fixed foreground, profile, contact witness, alpha separation.
Blobs: `near-keeper.png` `5e0b7a761286c0f575166094df128797e5174527`; `edge-witness.jpg` `7b0c3e9c72245184f10151bbfa88f4fec198e628`; `mask.py` `8892c28096e765298e6c8e7db8120da6e0dea35e`; `qc.json` `7ec5263f47ddb60aab1611536e350036655dd70e`.
