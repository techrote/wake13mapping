# Mothscreen Loft · editable bobbin and saddle

Original modeling from the [exact plate](https://github.com/techrote/wake13mapping/commit/742980673751bf2264de81236cafee25554f63ab), blob `667fb8a8187d5264ea36e36eb81d8071799bd8af`, and [native visual trace](https://github.com/techrote/wake13mapping/commit/5f0246a8ad1e6be2202671488746177a36a8ebd4), blob `721747493d432da92c6720ca142020f2a8f5c8fa`. The new ceramic is a closed lathed volume with a cut blind socket, separate bronze cradle pieces, metal pins and explicit pickup and saddle datums. No source pixels in the model. Nominal 102 mm wide, Blender +Z up, recess faces −Y. Depth and scale inferred. Plate-facing perspective recreates the main contact silhouette but is not pixel-matched or ready to composite in the room; reverse shows the closed ends. Front recess is deliberately blind rather than guessing a through-hole.

Initial frame intersected both bronze lip surfaces. A 3.5 mm lift of the neutral spindle origin was the first half-millimetre sample with no surface overlap, and all 13 sampled positions along the following 60 mm lift remained clear. Surface-sampled result, not exact contact or dynamic clearance. Blender 4.3.2 reopen: 16 objects, zero linked libraries. Two 650×410 RGBA poses with true transparent background. Next tighten the recess rim and compare projected datums to the original when a camera fit is wanted. No room backing, game integration or GLB claim.

[Editable Blender](mothscreen-bobbin.blend) · [front, seated](seated.png) · [reverse, lifted](lifted-reverse.png) · [comparison](two-views.jpg) · [reproduce](create.py) · [measurements](qc.json).

- `create.py`: `a4ec44bc07433287f7312ee31f57c41644b1f39d`
- `qc.json`: `88228165fb89c9f9c54fae6309d8eb5483e483b1`
- `mothscreen-bobbin.blend`: `ba655372cbaaa4d7861e92eeeb1e3c5417441c36`
- `seated.png`: `f57e2670792d4c6b5c338b645500ec116f4a734e`
- `lifted-reverse.png`: `a1d2c5275a49a27b140b59b4367cdcb03769c69a`
- `two-views.jpg`: `3a4dfbef9f31421188da08088673ceb9196ecedc`
