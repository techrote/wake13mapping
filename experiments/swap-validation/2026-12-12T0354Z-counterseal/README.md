# Counterseal · native gasket off/on test

03:54 UTC · **HOLD for seamless swap.** [Original / off / gasket on](compare.png), 3× nearest display of the native crop; output blob `3f32771825ccce6eb622570307916b412c4107b8`. PNG inputs and checks are native.

- [Room plate](https://github.com/techrote/wake13mapping/tree/3c9dd3a76a76fc39439ffe376d9231d13179ec60/batches/cinematic-environments/2026-12-12T0314Z-counterseal), 1672×941 RGB, blob `cc2a95f72a7398473469664983440572b9d3f93a`. Use x=[464,646), y=[617,712); not the redrawn press close-up.
- [Backing](https://github.com/techrote/wake13mapping/tree/caaa8250221d04e7b19fc5ded10d6375f509acde/experiments/backing-recovery/2026-12-12T0331Z-counterseal-platen) `66392fd5795374811774ca3ea343135c9d065b46` and [fitted straight-alpha gasket](https://github.com/techrote/wake13mapping/tree/a0c190aaa5dd173a6ae09ff3e667942620ef9e27/experiments/layer-separation/2026-12-12T0324Z-counterseal-gasket) `a45ff6fcf326e8131e68ea94c18360b41df0ad5e`: 182×95 RGBA, placed at (464,617), no scaling.

[Transform/checks](verify.py): alpha-composite backing over native source once; alpha-composite gasket over that result. 5,262 off / 5,261 on changed pixels, zero outside 5,627-pixel union support and outside the crop. All 1,518 connected clear pixels in the enclosed hole show the identical off backing. Fixed jaws and lower rim remain visually steady.

At native size the off image reads as empty, but at inspection scale a soft warm oval partly traces the old gasket. It could be surface wear; the preview cannot distinguish it from baked lighting. The on pose appears thinner and floats where the original front bevel had dark contact. Along local x=92, thresholding mean RGB >145, the far bright rim begins at y33 vs y31 and the near bright rim ends at y62 vs y66 (2 px and 4 px appearance differences, not silhouette geometry measurements). This fails the ≤2 px two-witness appearance check. No isolated shadow is present in either layer.

**Next:** fit the near bevel to the original rim first and compare a bounded on-only contact shadow to the off backing. Resolve the warm oval without flat-filling the metal scratches. Pass with both witnesses within 2 px and no recognizable double rim. No pivot, removal animation, inventory, runtime or viewpoint continuity claimed.

Tags: `fixed-camera` `alpha hole verified` `contact shadow unresolved` `appearance registration hold`.
