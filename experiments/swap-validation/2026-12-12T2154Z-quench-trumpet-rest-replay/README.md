# Quench-Glass · trumpet rest replay and lift control

**Static inspect passes; pickup remains on hold.** [Native crop comparison](proof.jpg): top is exact registered rest; bottom is a deliberate 24 px upward preview on the still-occupied bench. The lower mouthpiece and bell visibly double. The separate shadow is not authored or removed, and no movement state is verified.

Use the [frozen still](https://github.com/techrote/wake13mapping/commit/08c468f6810060843f2b1c4bc23ba0dc27dbabfe), 1672×941 RGB, blob `d586420819598fa13fb957a080217c130a730262`, and the [registered layer](https://github.com/techrote/wake13mapping/commit/fecafe0cd48391d2461b8978c260ec49d415989d), 354×179 RGBA, blob `8f437b30a73bfea59487f0f6161a5e4e8199bf6c` at (434,486). The layer's 37,105 zero / 25,315 opaque / 946 fractional cells were retained byte-exact in the input. [Contrasting mattes](mattes.jpg) preserve the mouthpiece and bell as visible solid surfaces: these are not empty cut-through holes.

Reinsertion at (434,486) changed **zero pixels** in the original. A diagnostic upward position (434,462) changed 26,210 pixels inside its new support, leaving **7,525 original opaque trumpet pixels** exposed. Zero unrelated background pixels changed, including the right-side fixture guard x=[831,1167), y=[302,704). Claim applies to this fixed camera, not gameplay, viewpoint continuity or lifting a prop physically. The authored preview crop is x=[360,1090), y=[420,745).

[Reproducer](validate.py) · [QA](qa.json). For genuine pickup, construct a clean bench and rail under the object's visible footprint, extract a separate contact shadow, then repeat rest and empty-state comparison with the fixed coil and clamps unchanged. Tags: cinematic, fixed-camera inspection, registered layer, negative lift control.

## Output blobs
- `proof.jpg`: `5afe29211ec87bac77222ca4e06ef6bcda913e4e`
- `mattes.jpg`: `f61f6c52c5ec0c0e070e7c85590e7e9b2a5b9acb`
- `qa.json`: `1d20d8d3ce0ec45173dcf35f18355e8e88567800`
- `validate.py`: `3d4f9c1944d36e28a6d366b600112d8dd02319c8`
