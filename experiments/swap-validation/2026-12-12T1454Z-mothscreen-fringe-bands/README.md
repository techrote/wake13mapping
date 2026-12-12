# Mothscreen Loft · fixed-view fringe witness

[Exact original](https://github.com/techrote/wake13mapping/commit/742980673751bf2264de81236cafee25554f63ab) RGB blob `667fb8a8187d5264ea36e36eb81d8071799bd8af`; [cutout](https://github.com/techrote/wake13mapping/commit/5f0246a8ad1e6be2202671488746177a36a8ebd4) RGBA blob `721747493d432da92c6720ca142020f2a8f5c8fa` at (970,448), 144×69; [empty candidate](https://github.com/techrote/wake13mapping/commit/da9b8f787139477fc96461f7e621eb506c8ce8cb) RGB blob `d3aa9ee4a0d777486e7484787ab3b9b4f37d0058`. Independent integer reblend on the 1672×941 source, zero edits outside the 2,426-cell gate, all 2,242 solid pixels exact. Aperture is a depicted blind dark recess, not a true alpha hole. Exact-fringe error 13.51 code/channel; shifting ±1 px raises it to 20.96–38.19 and loses nearly all solid-pixel equality. This excludes crop misalignment as the first repair.

Band the original 184 fractional cells by local y: upper 62 cells average 18.58, body 42 average 9.67, lower 80 average 11.59. **Hold off state:** repair upper traced highlight first, then isolate saddle contact shadow in a separate pass. Preserve bronze lips and outside pixels. [Original / off / replay / amplified error](witness.png) · [probe](witness.py) · [receipt](qc.json). No puzzle motion or engine admission.

- `witness.py`: `7679f91cd2126e4c098313abb1ca5518b07f31ca`
- `qc.json`: `6243be25c3823b1df1cc22b3c6ca801a73655d51`
- `witness.png`: `c99b8aa06b9f159c234ad188f2a421d9464e3257`
