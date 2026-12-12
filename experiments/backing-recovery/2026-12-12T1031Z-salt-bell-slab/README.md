# Salt Bell · local empty slab recovery

[Arrival plate](https://github.com/techrote/wake13mapping/commit/ddd6cb9a7b80fd56c16308261ec34388cb67ca69) `196da808e53460a2497da44b55355b27c0b9c3c0` and [transparent fork matte](https://github.com/techrote/wake13mapping/commit/f69244df5a6c7300624ea5de0df264b3b8177fe2) set native registration. The full-frame ImageGen donor was used **only within** a 12 px feather around the fork and slightly broader grip-shadow support. Native 1672×941 RGB, origin (0,0); 112218 changed pixels, zero outside the edit alpha. Matte, architecture and distant light untouched outside that patch. This is inferred bare slab texture, neither an independently photographed view nor a finished pickup. Next: exact on-state recomposite; isolate the original grounded shadow along the tine tips, do not paint that shadow into the movable fork.

- [donor.png](donor.png) · Git blob `d472b7197708f7d2170fc795b43c2aa2b6d009d7`
- [salt-bell-empty-slab.png](salt-bell-empty-slab.png) · Git blob `98f03efabe2dd15f9296f584a8515f178d3966b9`
- [bounded-mask.png](bounded-mask.png) · Git blob `b00fb7f13085fd9babf306e24933a8c9af48a796`
- [before-after.png](before-after.png) · Git blob `2e7725b7cfc235e89893faa0f379ff440a3ec76b`

[Transformation](patch.py) · [receipt](receipt.json)

## Exact donor prompt

> Strict fixed-camera clean plate editing of input original 1672×941 Salt Bell. Only remove the large ivory tuning fork in the very near foreground on the right-hand dark pitted worktop, including its contact shadow. Fill its old exact footprint with indistinguishable, original-looking dark warm-gray slab across the complete old fork and edge of old shadow, retaining scale, existing wear, mineral speckles, lit slope and pore size. No replacement object. Do not change the worktop edge, existing bevel, pillars, texture outside the fork and shadow, the salt-glazed bell, the stairs or anything other than fork+contact shadow. Keep exact camera and perspective, exact image framing, original lights. No tint shifts, no rearranged object, no text.
