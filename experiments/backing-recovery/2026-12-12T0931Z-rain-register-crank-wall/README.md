# Rain Register · backing behind the arrival-view crank

[Native bounded backing](crank-backing.rgba.png) · [off-state crop](proof.png) · [unaltered ImageGen donor](donor.png). Place 212×102 RGBA at (1224,310) on the [1672×941 arrival plate](https://github.com/techrote/wake13mapping/commit/e27fabc0ea78a130a0185684c86b26838a8ddc3f), blob `8ed24006b8c4adfd5c661834c91793370288a315`. The [pinned crank matte](https://github.com/techrote/wake13mapping/commit/232cbf74080f0e621fb43c18552481a3bd1d4e85), blob `c381d3ed65c1a92bb93d4d829d0aaa3e19efe523`, sets the gate. Local 268×152 donor context was at (1199,285); resized returned 1665×945 once to that context, then placed only within original crank support plus bounded feather. 4,624 changed pixels, zero outside support; 1,299 overscan pixels lifted the old edge and 1,935 protected gear witness pixels remained exact.

**HOLD for swap.** The wall texture reads well at thumbnail, but a faint diagonal shaft highlight remains visible at native/magnified scale, and the gear-to-crank contact reveal is not clean. Isolate those two narrow supports before any revised off/on compare. The later close-up is a different camera and not registered to this patch. No game interaction, motion or lighting claim.

[Reproduce](fit.py): use pinned sources as source.png and matte.png next to donor.png. [Metrics including SHA-256](metrics.json).
- `crank-backing.rgba.png` blob `8c6815782510d9abd85ce6291638e2b0e6aaacc0`
- `donor.png` blob `f4d042aeaf7f49e7dfd42084a422e04b0e3b5aa5`
- `proof.png` blob `e2b9d66f116f776b6c8159ce67febbcecd2531b6`

## Exact ImageGen prompt

Clean backing donor for this exact Rain Register arrival shot crop. Remove the ivory handle, its thin steel crank, and the small brass rotating pin attached to that steel crank. Reveal the same mottled teal-black wall texture behind the handle and the same stationary hub face behind the pin. Preserve the large stationary bronze drum and gear at the left crop edge, camera scale, metallic details, continuous wall grain and subtle color gradient. No new objects, no text, no reframe. Same rectangular crop, original proportions, localized paint-out only.
