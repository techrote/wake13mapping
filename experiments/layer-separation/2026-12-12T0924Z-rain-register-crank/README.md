# Rain Register · arrival-view crank

[212×102 native overlay](handle-native.rgba.png), crop origin (1224,310) in [the immutable Rain Register arrival plate](https://github.com/techrote/wake13mapping/commit/e27fabc0ea78a130a0185684c86b26838a8ddc3f), blob `8ed24006b8c4adfd5c661834c91793370288a315`. Matte retains exact original RGB; 3,358 nonzero alpha samples, 2,495 opaque. Crop-local axle and grip test points (37,70) and (180,37) opaque; separate wall point (35,28) is clear. Light and dark review: a thin dark contour remains by the upper porcelain edge and axle rim, so hold for bright backing relight. No independent cast shadow included or verified. The [straight-alpha ImageGen donor](handle-donor.png) is 1808×870, changes shaft/patina and is not a registered replacement. [Reproducer](fit.py): use the source RGB crop `212x102+1224+310` saved as handle-reference.png and the untouched donor. Next recover the wall only inside the vacated support, keeping the main gear stationary. The separate 09:18 close inspection is a different camera and needs its own fit. Tags: crank, fixed-camera cutout, bronze, ivory, arrival view.

- `handle-native.rgba.png`: `c381d3ed65c1a92bb93d4d829d0aaa3e19efe523`
- `handle-donor.png`: `6c2b297669c8c8bac32e030de866c4deff3ce14d`

## Exact ImageGen prompt

Isolate ONLY the original Rain Register bent steel crank stem and the pale worn porcelain handle from this exact side view, on true transparent RGBA background. Include the small round axle pin head and collar closest to the crank, and the dark washer under the pale handle; remove the large left brass mechanism, sprocket body, walls, cast shadow and lighting behind it. The single assembly follows the exact same orientation, position, length, contour, patina, reflection and ivory color; zero alpha around all edges, use silhouette faithfully with no new geometry, chrome highlights or text. Fit to the same close crop.
