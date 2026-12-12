# Diaphragm Landing · native crescent key trace

[Source plate](https://github.com/techrote/wake13mapping/blob/a135134df274a4920a04e845fe4e8bbf884df42a/batches/cinematic-environments/2026-12-12T1614Z-diaphragm-landing/diaphragm-landing.png) 1672×941 RGB, blob `5ba5a4eb1beb088e071d72903a7995c05f3307ac`. [Straight RGBA](crescent-key-rgba.png) `3c3754d4043aa310ee820ef0b0d648abf88fb746`, 290×295 at plate origin (1320,235). Visible attached pin and crescent are traced together; two dark retaining brackets are fixed foreground, and the oblique dark shadow on the plate is a separate unresolved region.

[Exact 8× coverage trace](trace.py): two polygons, subtract explicit bracket guards, then box filter to native coverage. RGB is preserved on fully opaque source cells. The 901 fractional pixels are geometric antialiasing, not glass or recovered, color-decontaminated edges. [Light/dark mats](mattes.png) and [QC](qc.json): 14,703 opaque, 901 partial and 69,946 zero-alpha pixels. Verified zero at both bracket faces, adjacent plate screw, inner crescent opening and shadow-side witness. Small visible notches at the bottom edge are genuine source occlusion, **not** actual cutouts in the key model.

Up next: create an empty enamel backing and explicitly separate the key’s shadow from bracket-only shadows. Keep the two brackets above the pasted key on reassembly. Until the missing surface behind the guards is explicitly authored, this is a visible-only exact-position overlay and not a clean pickup or animation.

Tags: fixed-camera, traced-RGBA, crescent-key, keep-foreground-brackets, backing-needed.
