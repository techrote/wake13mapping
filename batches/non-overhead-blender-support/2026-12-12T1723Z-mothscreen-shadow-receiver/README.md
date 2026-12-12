# Mothscreen Loft · isolate a useful shadow donor without double-darkening the saddle

Pinned [16:53 lip-corrected Blender fixture](https://github.com/techrote/wake13mapping/commit/80d89d0b9bd644b8f5422cbccfd5c27ce936002e), exact blend blob `b3628cbe5e4ea14114fb795555e17212be489379`. Source baseline [on plate](https://github.com/techrote/wake13mapping/commit/742980673751bf2264de81236cafee25554f63ab) `667fb8a8187d5264ea36e36eb81d8071799bd8af`; [refit matte](https://github.com/techrote/wake13mapping/commit/104a753fe619f387b925513b92fa0e10d19aefa2) `156cefc153a88b2d4ff4957ceb6c11a9c0a75796`; [old off plate](https://github.com/techrote/wake13mapping/commit/da9b8f787139477fc96461f7e621eb506c8ce8cb) `d3aa9ee4a0d777486e7484787ab3b9b4f37d0058`. Source paths there. Put files in scratch as donor.blend, plate.png, matte.png, off.png, and verify Git blobs first. Render with `blender -b donor.blend -t 6 --python-exit-code 9 --python shadow.py` then `python compare.py` (Pillow, SciPy, NumPy and ImageMagick). No saved changes to the model or sources.

**Negative acceptance result, useful shape donor only.** Compare RGB on a diffuse override with identical camera, lamp, seed and visible fixed geometry, bobbin casting without appearing in camera vs bobbin removed. Three separate 16-bit raw on/off pairs, direct light only, two-alpha witness unchanged within each pair. No wall or bench receiver added. Cam at x=.011,y=−.47,z=.10; fitted by isolated bobbin alpha, 0.8303 IoU, glass and source lighting neither physically calibrated. The measured ratio is a luminance-like mean of raw output channels, not a saved material or bounces.

Native receiver mats are alpha only, **144×69 positioned at (970,448)**. Require near-full projected receiver alpha, underlying unoccluded brightness, actual refit matte alpha=0 and y≥28 local; 2,509 valid pixels, no edits to original baked colour. Preview rows amber/cool/fill and columns source on, old off, alpha shape, aggressive multiplication test. Visual QC: amber lands under left saddle lip and clears the wall ghost above; cool hits the opposite foot hard; fill hugs right lip. See [native evidence](qc.json) and [comparison](compare.jpg).

| Light candidate | Visible footprint >10% | On-plate error at footprint before → after full darkening |
|---|---:|---:|
| Amber | 745 px | 0 → 50.26/255 |
| Cool | 700 px | 0 → 136.32/255 |
| Fill | 547 px | 0 → 56.79/255 |

Every evaluated receiver pixel in this old backing is already identical to the on plate. That tells us not to darken it again and says nothing about the strength the physically correct off plate should have. The remaining wall ghost is above this fixture and does not belong in the receiver mask. Next get a genuinely clean receiver and fit restrained amber strength with a held-out contact strip, or retire the mask if fit is poor. No on/off approval, no inferred room coordinates, no runtime.
 
## Published blobs
- [compare.jpg](compare.jpg): `a884bdb564f9737780d20d42ac4ced692749bb10`.
- [amber-witness.png](amber-witness.png): `0a570485a11a9a9f2a0d73c466d23713158b1a6f`.
- [cool-witness.png](cool-witness.png): `2ff8b7b1165e9fc9b8e8d9d5d237add66c970525`.
- [fill-witness.png](fill-witness.png): `af3c8c5738a03a067be26251816d905a93b8c284`.
