# Limeglass calibration weight · editable prop study

Source [Limeglass Tension Office](https://github.com/techrote/wake13mapping/commit/c6084d1d93ee50193f79070bbb9f440fedb742b4), 1536×1024 PNG blob `9f35e54d606ae6c39c91543fbd607421ac017c6a`. Review [source-like three-quarter](hero.png), [keeper-side inspection](bore.png), [editable Blend](limeglass-weight.blend). Each render native 760×500 RGBA, origin (0,0) within its own camera. The poses are inferred by eye; the hero cannot be dropped over the source as a pixel-aligned replacement.

Two separately modeled cast ends, turned ferrules, ceramic wrapped shaft with individual crossed curves, end pin and linked movable bronze bail with a named pivot. Metric authoring hypothesis: cast body approx. 316 mm between end faces, 168 mm max diameter, +X along handle and +Z up. Pivot (-169,0,79) mm and slate contact datum (0,0,1) mm; neither calibrated. Circumferential mesh around the ring opening is closed/manifold and the aperture remains physical (the solid cast plate is visible through it from the bore inspection camera). Confirmed reopen in Blender 4.3.2: 39 objects, no linked libraries or render image dependencies. Much brighter studio reflections than the source; fix source-view angle and darken both rims if selected. No transparent pickup replay, calibrated fit, collision, GLB, or story/main changes. [Procedural build](build.py).

- limeglass-weight.blend `dcf6922a0ad3b02678b079c25c098f3551d9e7eb`
- hero.png `d3c04aa8fa0df351aa8b82aefb43a2cffb672ca9`
- bore.png `16adb0145fb6f874e77f54837b46f960eb15d471`
