# Salt Bell · ivory fork

Native crop origin **(858,586)** and dimensions **772×282** in the [exact 1672×941 arrival plate](https://github.com/techrote/wake13mapping/commit/ddd6cb9a7b80fd56c16308261ec34388cb67ca69), blob `196da808e53460a2497da44b55355b27c0b9c3c0`. No rescale, recoloring or generated replacement: hand-traced visible shape at 4× and box sampled to native alpha. All nonzero-alpha RGB comes unmodified from the plate; 58,234 opaque and 2,233 fractional pixels. The open prong interior at scene (1250,712) is truly transparent; grip witness (940,802) is a viewing aid, not a hinge.

The fork reads on both mattes and retains a faint dark top fringe, most visible on the pale one. The floor/slab contact shadow is deliberately not painted into this layer. The source scene still contains both fork and shadow, so this cannot qualify pickup, movement or the empty slab. Next: generate bounded, native-registered slab backing while keeping slab edge, lighting and veining fixed; then separately treat contact shadow. [Trace](fork.py) · [matte receipt](matte.json).

- [fork.png](fork.png) · Git blob `02d8773f706f657cd99973c39ec69629b78fb2b6`
- [dark.png](dark.png) · Git blob `50667709ee0fc96a2bb50e3d02ce0c8e31533886`
- [light.png](light.png) · Git blob `bd88421c198e00a33c0b611797e3688e261f4635`
