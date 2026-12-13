# Limeglass · empty plinth, fixed camera

[Pinned scene](https://github.com/techrote/wake13mapping/commit/c6084d1d93ee50193f79070bbb9f440fedb742b4), source blob `9f35e54d606ae6c39c91543fbd607421ac017c6a`, and [registered weight and bail](https://github.com/techrote/wake13mapping/commit/7f3e0f4c2249e9ded016e554b5bdf5acc67405eb). [Before/after crop](pair.jpg) · [Native backing patch](backing-patch.png) · [Raw generated context](raw-empty-context.png) · [Patch script](patch.py) · [QC](qc.json).

Patch origin (201,559), 372×202 pixels, on the 1536×1024 source. After resizing the edit context to the 540×360 source crop, paste through the expanded object cutout and delineated contact footprint. The first mask left a visible narrow shadow ghost; extending the footprint removed it without changing the plinth silhouette. All 52,703 changed pixels are within the stated patch and zero changed outside. The wall-to-stone boundary and the plinth front edge remain readable. Local sheen differences are candidate evidence, not photometric calibration. No independent moving shadow or lift test. Next: compare rest and lift to check the ring aperture and repaired contact strip.

## Exact edit prompt

```text
Single precise local object removal in this same WAKE13 stone plinth crop. Remove the bronze dumbbell-shaped weight and its attached front ring. In the space they occupied reconstruct the same gray-blue wall behind it and the same dark grey rough stone top beneath it, consistent with the existing straight plinth front and back edges, existing light, color and texture. Remove its soft contact shadow, but do not remove stone nicks, seams, wall ledge, panel lines, trim, surrounding catwalk, objects, or any other content. No new set, camera movement, warping, pan, zoom, signs, text or colors. 3:2 fixed canvas, match all visible unmasked geometry exactly. Only the bronze weight and ring leave the frame.
```

- raw-empty-context.png: `f875f507f03d6bb919910794fefe7b2b99aabbe2`
- backing-patch.png: `2aca3a0f7dbb0d28173c86b04ab3d38ea9e9618b`
- pair.jpg: `80659fdec97b6789299ce5318d26edd2c0b2f194`
- patch.py: `165147a7e0763ffe98b17480ec08b5fb296df2ea`
- qc.json: `563e93e7bcf6cd937ff8ffed1603c15affa39feb`
