# Counterseal · loose gasket cutout

03:24 UTC slot · **Fixed-view fitted foreground object.** [Pinned room plate](https://github.com/techrote/wake13mapping/blob/3c9dd3a76a76fc39439ffe376d9231d13179ec60/batches/cinematic-environments/2026-12-12T0314Z-counterseal/the-counterseal.png), 1672×941, blob `cc2a95f72a7398473469664983440572b9d3f93a`. Direct native crop x=[464,646), y=[617,712), 182×95, blob `560ca6ade3297a74e94ce260b7aadc203a735fd1`. The fit is to the room plate, not the separately redrawn inspection.

[Native 182×95 RGBA](gasket.rgba.png) at (464,617), blob `a45ff6fcf326e8131e68ea94c18360b41df0ad5e`, fitted local outer box x=[32,153), y=[30,69). [1736×906 ImageGen donor](donor.png) blob `1ab698fba1a5c78db6ef6a361f8f3433ac977c32`, transparent haze below alpha 24 cleared, trimmed, resized and placed as specified in [fit.py](fit.py). [Source / dark / light proof](proof.jpg), shown at 2× nearest sampling, not a higher-res registration claim. [QA](qa.json): the enclosed center contains 1,518 fully clear pixels; 14,900 total clear, 1,977 partial, 413 opaque. No fake matte or painted shadow.

The ellipse is fitted to the source rim by eye, not traced exactly. The new ring is duller and bevel/contact contour differ; the center and annulus read correctly on both mattes. Do not composite over the still-baked gasket. Next recover scratched platen inside the ring and residual contact shadow in a separate bounded backing step, then compare original and lift-off for ghosting. No possession state, movement or runtime claim.

Tags: `gasket` `closed alpha hole` `fit by rim` `needs backing` `same-room fixed view`.

<details><summary>Exact built-in ImageGen prompt</summary>

Extract only the one thin pale seal gasket ring lying flat on a dark circular press platen. Use the exact supplied 182×95 crop, copy the actual shallow flattened ellipse, perspective, slight uneven antique ivory material, and fine beveled edge. Preserve native framing, center and diameter. The annulus is solid with an antialiased edge; the whole enclosed center opening is exactly transparent. Everything outside the gasket is exactly transparent too. Remove the upper left edge of the press, metal scratches from the platen, specular sheen from the platen, the contact shadow, and all surrounding material; preserve only highlights attached to the ring itself. No new appearance, thicker rim, claws, cylinder, alternate pose, text, artificial shadow, checkerboard or matte. A real straight-alpha PNG.

</details>
