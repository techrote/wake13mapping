# The Calibrated Silence · pressure key cutout

[Native 1672×941 source](https://github.com/techrote/wake13mapping/blob/997ec75733cca7908e89e357809d7c27d1c6a0c6/batches/cinematic-environments/2026-12-12T0614Z-calibrated-silence/calibrated-silence.png) `c91d5fea48499d719cc7a73c1ea0414e3d1ac781`. Native 290×153 source crop at (344,514), input blob `6784e79743e5745efd70a07b1ecf460ce720bac5`; [unmodified 1727×911 donor](key-donor.png) `161d6e3cb89fa4ac79a66afa824fa8f659f8c122`. [Native fitted straight RGBA](pressure-key.rgba.png) `9b71655648d84a582ed4274876fd12126a80e806`, same origin. Single [Lanczos fit](fit.py), approximate residuals 5.1/2.5/2.2 px (knob center, collar, tip). No in-scene paste or backing done.

[Dark and light matte check](comparison.jpg) `d8a5938c8b44ce4c3ba6dfacb76be7ad67e37591`: clean simple shape, no false holes or retained bench pixels visibly in the cutout, 35,518 zero-alpha / 8,456 partial / 396 full. Most hard ceramic is near-opaque but not exact alpha 255. The nearer cradle uprights overlap the key in the original and must be separate; donor key is complete, and placing it over the current unprepared crop would cover fixed metal. HOLD the swap until there is a bare socket, foreground cradle matte and optional separate contact shadow. Tags: fixed-view, ivory, pressure key, removable, cradle occlusion. No animation/puzzle or game readiness.

<details><summary>Exact ImageGen prompt</summary>

Extract only the ivory and bronze hand-held pressure key lying horizontally in this exact same WAKE13 fixed-camera crop: circular bone-white knob at left, short brass collar, tapered ivory body, ceramic lip and stubby brass tip at far right. Take all of the object, but no horizontal ledge, upright gold supports, case, background, lighting glare around it or shadows. Preserve exact viewpoint, size relative to framing, tabletop eye-level tilt and coordinates, contour, minor ceramic pitting. True RGBA on transparent, antialias only, opaque material, consistent straight alpha, no checkerboard or ghost matte, no text. Don't redraw the hardware which holds it; cut out just the removable key.

</details>
