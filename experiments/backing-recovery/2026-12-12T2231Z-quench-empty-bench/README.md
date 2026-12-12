# Quench-Glass Listening Bay · empty ear-trumpet bench

Fixed camera backing trial. [Native empty state](empty-bench.png) · [Original/empty proof crop](proof.jpg) · [Native placement mask](donor-mask.png) · [QA](qa.json). With the trumpet gone the blue-grey skid plate and worn orange reflections read cleanly. No camera change or puzzle implementation. A distinct movable contact-shadow layer and a lift replay are still needed before admitting pickup.

## Reproduce

Use original [plate at 08c468f](https://github.com/techrote/wake13mapping/commit/08c468f6810060843f2b1c4bc23ba0dc27dbabfe), 1672×941 RGB blob `d586420819598fa13fb957a080217c130a730262`, as `parent.png`. Use published [trumpet cutout at fecafe0](https://github.com/techrote/wake13mapping/commit/fecafe0cd48391d2461b8978c260ec49d415989d), RGBA 354×179 blob `8f437b30a73bfea59487f0f6161a5e4e8199bf6c` at (434,486), as `prop.png`. Crop source at (345,365), 512×384. ImageGen returned 1448×1086, then resized by Lanczos into the included 512×384 [registered donor](registered-donor.png); no claim of recovering unseen original pixels. [compose.py](compose.py) dilates/feathers the original alpha support plus an explicit shadow footprint and pastes only within that aperture. 48,020 pixels changed; **0** outside the mask, including **0** within the pre-existing fixed fixture guard. All 26,261 prior prop-support pixels are replaced, with no visible duplicate in the inspected proof. Static placement checked; contact shadow was approximated for removal, not separately extracted.

Tags: fixed-camera, cinematic, clean-plate, bronze prop, masked backing, pickup pending.

## Exact ImageGen prompt

Edit this exact close crop into a donor for a fixed camera industrial adventure game: remove only the long dark brass ear trumpet laying across the foreground workbench, including its dark contact shadow. Its broad bell is at right and little mouthpiece at left. Behind it continue the existing chipped blue-gray worktop plane and its rear skirting line in their existing perspective, with similar worn blue-gray texture and faint warm bounce. Leave the bent metal rails, yellow bolted backplate and metal coil at far right in precisely the same locations. Keep same camera, exact composition/crop and lighting. Do not alter framing, sharpen, add props or relight. No text, diagram, or markings. The bench should simply be empty where the trumpet was. Output just the full reference crop with that one object's absence.

## Output blobs
- `empty-bench.png`: `782c42b24d9174e71dbc6aaf6cba802c4302cb80`
- `registered-donor.png`: `9da171cc783d029b6f72695a73c0c757af962aa4`
- `donor-mask.png`: `ca96bc39a13c37c0cc36d49cfe617ad47094f6c8`
- `proof.jpg`: `10e568c68ffb5a10c6b8df34e9bfb0ad67a8d00c`
