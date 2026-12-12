# Counterseal · platen reveal

03:31 UTC slot · **Bounded fixed-camera backing trial.** [Pinned overview](https://github.com/techrote/wake13mapping/blob/3c9dd3a76a76fc39439ffe376d9231d13179ec60/batches/cinematic-environments/2026-12-12T0314Z-counterseal/the-counterseal.png), 1672×941 RGB, blob `cc2a95f72a7398473469664983440572b9d3f93a`; [fitted gasket](https://github.com/techrote/wake13mapping/tree/a0c190aaa5dd173a6ae09ff3e667942620ef9e27/experiments/layer-separation/2026-12-12T0324Z-counterseal-gasket) blob `a45ff6fcf326e8131e68ea94c18360b41df0ad5e`. Same 182×95 source crop at (464,617), blob `560ca6ade3297a74e94ce260b7aadc203a735fd1`.

[Bounded reveal PNG](platen-reveal.rgba.png), 182×95 RGBA, blob `66392fd5795374811774ca3ea343135c9d065b46`. Place at the exact crop origin over the baked object. From the [1736×906 raw donor](donor.png) `6aa000b873e4f3e330630f9025165a340f3f6f65`, resize once and apply a feathered annular mask with protected central scratch witness. The bronze jaws and bright lower bevel remain unchanged. 5,262 changed pixels within 5,627 nonclear mask pixels, zero outside. [Source / donor / bounded comparison](proof.jpg) · [Exact transform](bounded.py) · [QA](qa.json).

At thumbnail scale the ring disappears and the workbench remains legible. The native crop preserves a subdued warm oval on the platen: it could read as wear, but original contact light/shadow is not independently calibrated. The press lever, stand and surrounding room do not drift. Next do the same-view on/off composite and inspect the bevel lighting; separate a contact shadow if necessary. No lift motion, inventory, game code or qualified toggle.

Tags: `bounded backing` `gasket removal` `fixed camera` `platen scratches` `residual highlight`.

<details><summary>Exact ImageGen prompt</summary>

Create a clean backing donor from this exact 182×95 Counterseal press crop. Remove ONLY the one pale gasket ring lying on the dark elliptical metal platen, and its narrow contact shadow. Reconstruct the existing brushed dark bronze/steel surface under and around that gasket, extending its actual curved concentric tool scratches and original faint warm highlight. The platen is not a new object; preserve the top-left bronze jaws and lower bright platen bevel in their exact positions, as well as everything else. Do not erase, brighten, warp or invent a new disk, hole, handle, line or decal. Same angle, scale and crop. No alpha, text or UI; backing donation only.

</details>