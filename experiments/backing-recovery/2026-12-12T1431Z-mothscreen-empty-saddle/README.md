# Mothscreen Loft · empty saddle backing trial

[Original plate](https://github.com/techrote/wake13mapping/commit/742980673751bf2264de81236cafee25554f63ab) native RGB blob `667fb8a8187d5264ea36e36eb81d8071799bd8af`; [native bobbin cutout](https://github.com/techrote/wake13mapping/commit/5f0246a8ad1e6be2202671488746177a36a8ebd4) RGBA blob `721747493d432da92c6720ca142020f2a8f5c8fa`, 144×69 at (970,448). Full 1672×941 donor is preserved as evidence, not substituted for the original. An 81-offset test against the two fixed saddle-lip patches selected donor read offset (−1,0), causing witness errors 15.00 / 16.11 and 3px rim error 24.34. Iteratively diffuse the boundary colour residual 320 steps inside the cutout only.<br>Exactly 2,426 parent pixels changed, all inside the support; opaque replay is exact. Fractional replay mean absolute error moves from 21.17 without correction to 13.51 with it. **Hold removal state:** the same fixed mask still leaves a visible bobbin-shaped halo/highlight. A new local soft shadow/edge gate is needed before this can serve as a clean off state. Retain the underlying base and both bronze lips; no pilot or runtime change.

[Empty draft](empty-saddle.png) · [original / off / replay](patch-proof.png) · [exact donor](donor.png) · [transform](register.py) · [metrics](qc.json). Tags: cinematic, backing, fixed mask, partial replay, HOLD.

Exact built-in ImageGen edit prompt, with original RGB plate supplied:

> Pixel-registered small inpaint on the ATTACHED exact WAKE13 Mothscreen Loft still 1672x941. Remove the one cream ceramic bobbin under the amber lamp at x1018–1084,y452–500. Keep the little BRONZE U-shaped saddle, its two curved upright arms and front metal lip, rails, table, all lighting and texture entirely unchanged; replace only the bobbin pixels with the dark warm wall behind it at upper part and the empty saddle bed below. Do not move the saddle, alter shadows outside the bobbin silhouette, repaint the room or change framing/resolution. This is the exact same fixed camera with an empty fixture, not a reinterpretation. No labels or UI.

- `donor.png`: `d862e726bba673ebcc0e52fcd9f7088b7ef4bd92`
- `empty-saddle.png`: `d3aa9ee4a0d777486e7484787ab3b9b4f37d0058`
- `patch-proof.png`: `c628bc83a42b8cdb474bb407043427f2a40897a5`
- `qc.json`: `9d5a53f5c85861ff29e5bacb5b30f91bca37d1e9`
- `register.py`: `ce1c563a5a29e984e14702a1a9d32194675e6194`
