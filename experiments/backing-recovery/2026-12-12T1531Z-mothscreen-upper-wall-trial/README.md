# Mothscreen Loft · local wall halo tradeoff

Exact [base](https://github.com/techrote/wake13mapping/commit/742980673751bf2264de81236cafee25554f63ab) blob `667fb8a8187d5264ea36e36eb81d8071799bd8af`; [prior backing](https://github.com/techrote/wake13mapping/commit/da9b8f787139477fc96461f7e621eb506c8ce8cb) blob `d3aa9ee4a0d777486e7484787ab3b9b4f37d0058`; [registered upper-fringe sprite](https://github.com/techrote/wake13mapping/commit/104a753fe619f387b925513b92fa0e10d19aefa2) blob `156cefc153a88b2d4ff4957ceb6c11a9c0a75796`. Independent upper-wall correction: rowwise linear RGB fit from visibly fixed side strips, feather inside original crop (970,448,144,69) limited to y<25 within three pixels of bobbin support. 1,274 RGB cells changed; 284 extend outside the old matte but all stay inside the new upper gate, no cradle/lower contact pixels changed. Exact solid replay remains; upper fractional error worsens **10.31→18.29** and total fringe **10.72→13.44**. The off state looks less spotlight-shaped but the upper seam is not cured. **Retain as adverse evidence only; do not replace the current fixed replay.** Re-estimate upper empty wall and new sprite fringe as a pair or split contact illumination, rather than continuing to fit the existing sprite against incompatible backings.

[Trial off image](off-upper-wall.png) · [source / previous off / trial off / replay](witness.png) · [repro](repair.py) · [metrics](qc.json). Tags: cinematic, local backing, experiment, HOLD. No game state changed.

- `repair.py`: `2dfdfe1aea4489ae83265aba599112a7b8aec322`
- `qc.json`: `1ef1c09446b674bce361c1000f6011aa36557fde`
- `witness.png`: `adf26e33148acc6e27bf4649065ae175c00199e4`
- `off-upper-wall.png`: `4f4fb762119a8956e5a1fc91d8da9190fd9a3672`
