# Thread Gauge: modeled hook contact check

[Exact editable artist model](https://github.com/techrote/wake13mapping/blob/a3961308590a4693645e4acb22adffb6288b8fe0/batches/non-overhead-blender/2026-12-12T0553Z-thread-gauge/thread-gauge.blend), blob `c0ae45b511d8ac2a67d3345a93af57dce554375e`. Blender 4.3.2. No edits to the model or reference plates; units are model units, not physical measurements.

[Eight sampled poses](thread.json) compare the evaluated, world-space, bevel-included mesh of Independent chain link 3 and Porcelain weight open hanger. [Test](thread-contact.py) uses surface BVH and axis-aligned extents. Frames 1 and 112 have overlapping extents on all three axes and zero triangle overlap; contact is not yet established. Frame 14 already has a vertical gap ≥0.00396, frame 28 ≥0.0580. At frames 54 and 76 at display separation, X gap ≥0.26612. Both objects have no intersecting surfaces at sampled poses. Bound gaps are not shortest-distance measurements and sparse frame samples do not certify a swept path.

Use this as a prep witness for the artist: preserve the fixed chain and place the contact inside the hook throat by measuring a local nearest-surface gap on frames 1/112, then solve contact shadow separately. No substitute 3D asset, scale inference, camera re-registration or runtime acceptance. Tags: modeled contact, chain, porcelain, in-place sweep witness.
