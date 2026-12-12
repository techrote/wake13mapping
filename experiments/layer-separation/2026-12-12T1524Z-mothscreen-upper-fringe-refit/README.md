# Mothscreen Loft · a bounded upper fringe correction

[Exact original](https://github.com/techrote/wake13mapping/commit/742980673751bf2264de81236cafee25554f63ab) blob `667fb8a8187d5264ea36e36eb81d8071799bd8af`, [exact native trace](https://github.com/techrote/wake13mapping/commit/5f0246a8ad1e6be2202671488746177a36a8ebd4) RGBA `721747493d432da92c6720ca142020f2a8f5c8fa` and [tentative empty backing](https://github.com/techrote/wake13mapping/commit/da9b8f787139477fc96461f7e621eb506c8ce8cb) blob `d3aa9ee4a0d777486e7484787ab3b9b4f37d0058`. Follow [upper witness](https://github.com/techrote/wake13mapping/commit/ff67ef6ed2ddfa6414343ce4d792265982b90f23); inverse-compensate RGB only on the 62 upper fractional cells with ±40/channel change limit. Native crop 144×69 at (970,448); exact alpha and opaque RGB preserved, zero changes outside gate. Upper mean absolute channel error **18.58→10.31** and whole fractional error **13.51→10.72**, both against the same estimated backing used in the fit. This is not independent backing validation or the queued ≤6.76 whole-fringe target. Original off-state halo still visible, untouched by this sprite-only change. Mattes show no major new outline at enlarged scale. Keep bounded candidate and original together; next correct off-plate highlight with a separate gate, then check again on a new backing rather than further fitting the current draft.

[Native reposition-free RGBA](bobbin-upper-refit.png) · [dark](dark.jpg) · [light](light.jpg) · [transform](fringe.py) · [receipt](qc.json). Tags: cinematic, alpha-preserving, fringe, registered, hold-off-state.

- `fringe.py`: `3549bdba673e6058ef3116c6fa859f9b16607fc3`
- `qc.json`: `5242ccc17dce8c709bf05afb520eb3ca778db3ed`
- `bobbin-upper-refit.png`: `156cefc153a88b2d4ff4957ceb6c11a9c0a75796`
- `light.jpg`: `bf36c65f6a525978f4600ff9db9082fb43375673`
- `dark.jpg`: `2a1ef778e6b3dd20c056d9aa99c438aa2032cc38`
