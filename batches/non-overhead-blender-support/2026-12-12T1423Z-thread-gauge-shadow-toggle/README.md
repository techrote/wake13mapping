# Thread Gauge · isolated link shadow

Pinned [seated artist source](https://github.com/techrote/wake13mapping/commit/fbc5f56b8de3f379d98dc489b9b1d7f9d1103dc3), exact Blender blob `b7ae5c5d065dd76e8068f569cf6d8110bbf6f7a8`. Matched Blender 4.3.2 Cycles renders at frame 1, source-facing camera, 570×600 RGBA, 48 samples. Only the third chain link’s shadow-ray visibility toggles. All alpha values match. In the projected hanger box [378,173,453,319), 617 of 2,798 opaque pixels differ by more than 2 levels in one channel, and 301 by more than 8; average absolute shift 1.99 per RGB channel over all opaque pixels there. Main change is at the porcelain hook cap. The witness is a rendered local occlusion effect, not a physical seated-contact claim or the cast-shadow layer of the original background still. No .blend/source changes. Use the localized difference for a contrast target, not as a paste-ready original-camera shadow.

[Shadow off](without.png) · [on](with.png) · [detail and amplified difference](contact-preview.jpg) · [probe](contact.py) · [measurement](measure.py) · [receipt](qc.json).

- `contact.py`: `026342f1395d4d32b3330d2bc7818407b5b9b0b2`
- `measure.py`: `71b154ca66503a11e3f6b542bf442300cc02e3b9`
- `with.png`: `747c3ad0b7130eeb3616f9fbcbbfbb25c7750a41`
- `without.png`: `09867ac73fa7a702774ba664fc44c6b6a0f710b9`
- `contact-preview.jpg`: `a87202fc4a53a53efb28d154a3aa136716043e57`
- `qc.json`: `8c9e93f229ddfc6fd753b8eee5295ab5ec3595d8`
