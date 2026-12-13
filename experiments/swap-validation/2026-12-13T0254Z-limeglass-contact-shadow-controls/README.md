# Limeglass · contact shadow negative controls

Tested the already registered **Limeglass Tension Office** source, weight, backing and independent contact shadow at native 1536×1024. This is a fixed-camera comp test, not a physical cast-shadow model. Use the shadow at rest and disable it on lift; neither dragging it with the prop nor leaving it behind passes.

The same +10,−28 lift was used for all three raised states. With the contact layer off, **8,319/8,319** exposed old-footprint pixels exactly equal the clean backing. With it carried by the prop that falls to **5,223**, while leaving it at its rest anchor passes **8,272** and leaves **7,095** visible stale-shadow pixels on the original shadow footprint. All three classify the transparent ring-hole witness at (243,675) as clear, and all preserve the frame outside (199,535)–(590,767). A single hole check would miss both errors. No edits to the alpha matte or original plates.

[Four-state review](witness.jpg) · [counts](results.json) · [reproducer](witness.py). The lower ring matte still has a pale fringe. Keep polished pickup and the reverse-view state on HOLD.

| Exact input under wake13mapping main 4505f4b5863a838fb0c8a3105340d28f5429f0dd | Git blob |
| --- | --- |
| batches/cinematic-environments/2026-12-12T2314Z-limeglass-tension-office/limeglass-tension-office.png | 9f35e54d606ae6c39c91543fbd607421ac017c6a |
| experiments/layer-separation/2026-12-13T0024Z-limeglass-ring-weight/layer.png | 6b8290cfb01d8b830c0096bc079315789b1bb857 |
| experiments/backing-recovery/2026-12-13T0031Z-limeglass-empty-plinth/backing-patch.png | 2aca3a0f7dbb0d28173c86b04ab3d38ea9e9618b |
| experiments/layer-variations/2026-12-13T0131Z-limeglass-contact-shadow/contact-shadow.png | 70dbc357a6f30caad80a661b13290e055cc4dd95 |

Run with Pillow + NumPy and these files named source.png, weight.png, backing.png, shadow.png. Tags: fixed-camera, rebuild, transparency, contact shadow, negative control.
