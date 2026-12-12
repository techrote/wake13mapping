# Salt Bell · rest and lifted layer study
At 1672×941, inherited the [original plate](https://github.com/techrote/wake13mapping/commit/ddd6cb9a7b80fd56c16308261ec34388cb67ca69) blob `196da808e53460a2497da44b55355b27c0b9c3c0`, [fork matte](https://github.com/techrote/wake13mapping/commit/f69244df5a6c7300624ea5de0df264b3b8177fe2) blob `02d8773f706f657cd99973c39ec69629b78fb2b6` at (858,586), and [empty-slab study](https://github.com/techrote/wake13mapping/tree/main/experiments/backing-recovery/2026-12-12T1031Z-salt-bell-slab) blob `98f03efabe2dd15f9296f584a8515f178d3966b9`. No new generated donors or geometry; exact transform in [compose.py](compose.py).

Stack: bare slab → [neutral darkening RGBA](shadow-estimate.png) at (0,0) → original fork matte, unmodified. The shadow is an estimate from same-channel darkening inside the prior backing patch, within 32 px of the matte and off the solid fork. It contributes 30,979 pixels. Mean channel error against the original in those pixels fell 39.32→7.48; over the whole backing patch, 13.04→4.26. Zero pixels changed outside the prior edit. [Crop](comparison.jpg): top original, middle plain fork over backing, bottom added contact shadow.

**Visual research, not an exact rest recomposite.** The inferred shadow can absorb some donor texture differences; toe-edge exactness and game input are not qualified. For an exact pre-click view use the original plate; for an object-lift experiment use the bare slab and fade this shadow independently, without baking it into the object. Tags: salt-bell, registered, contact-shadow, layer-state. [Native recomposition](assembled-study.png) · [receipt](receipt.json).

Output Git blobs:
- `compose.py`: `9ad8f1287bc5c04265306796cbe3ecb1246eb355`
- `receipt.json`: `c9da064fa32ea988fddf0e67c083d704380b9e86`
- `shadow-estimate.png`: `c8d3b99d6fd6eed7a6967069061d022490e42e5f`
- `assembled-study.png`: `c3b0d976c31c0e71290752e30e73147270f6ce37`
- `comparison.jpg`: `968e3a60c7961d802fbf0c3d6b8077097d392aed`
