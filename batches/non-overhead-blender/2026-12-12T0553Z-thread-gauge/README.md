# Thread Gauge · porcelain crescent and weigh hook

[Editable Blender assembly](thread-gauge.blend) · [Two-view inspection](inspection.jpg) · [Source-facing RGBA](source-facing.png) · [Independent rear RGBA](rear-detached.png).

Sourced from the [actual original 1672×941 plate](https://github.com/techrote/wake13mapping/blob/a40f3624eff6cd1b54361332cc4a423a6e809dc5/batches/cinematic-environments/2026-12-12T0414Z-thread-gauge/thread-gauge.png), `113cd028452e3c1a192089f5e134d49f43083733`, and [six-anchor helper](https://github.com/techrote/wake13mapping/tree/6cc63d8f172855e3139c59e7b7d669c3c0dd899f/batches/non-overhead-blender-support/2026-12-12T0523Z-thread-gauge-anchors). The rear construction, thickness and linkage are inferred; the two reference views disagree by 13.7 px RMS on a similarity fit. No physical scale or exact camera solve claimed.

Solid crescent glaze spine, inset guide, separate axle parts, four loose-looking but fixed links, stepped bench foot, and detachable porcelain weight. Original procedural ceramic and bronze. Removed a floating glaze trim visible in the first rear inspection. The two cameras are perspective; the second view also poses the detachable group away from the chain for assembly inspection. Frame 1 is attached pose, 28 drops slightly, 54–76 exhibits the detached pose, 112 returns. `WEIGHT_CTRL` only moves the detachable parts, not the fixed eye or chain. The pose study is not a gravity or drivetrain simulation.

Blender 4.3.2 headless reopen: 58 objects, 41 meshes, 6 curves, no external images or linked libraries, four fixed witnesses exactly stationary over 112 frames, 0.52 model-unit lateral shift at 54. Two geometry-ray holes compared against two adjacent blocked controls. [Audit](verify.py) and [recipe](model.py). Native 760×800 RGBA, contrasting mattes checked. No guaranteed world collision, animation binding, pivot-scale calibration, or runtime shading. Next establish visible hook-to-link contact and a separate contact shadow at the target gameplay camera.

Blob IDs: blend `c0ae45b511d8ac2a67d3345a93af57dce554375e`; front `7beee950ee181e46c5274c7f22dd6450bbe08cba`; rear `c502b3e9d6df03c611ed4fa4ba5e730bf3b8105c`; inspection `b4d4f6055102e002bd074f480b2ab0db5280ebc9`.

Tags: `cinematic` `porcelain` `bronze` `editable 3d` `detachable weight`.
