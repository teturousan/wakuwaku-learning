# Repository layout

2026-11-30 inventory. Runtime paths remain unchanged to protect existing lessons and service-worker caching.

| Folder | Images | Bytes |
|---|---:|---:|
| archive/images/monster | 3 | 298977 |
| archive/images/originals | 5 | 10195159 |
| archive/images/webp | 5 | 1387760 |
| (root) | 1 | 2459 |
| images | 231 | 33271461 |
| images/boys | 20 | 157626 |
| images/derived | 31 | 267686 |
| images/english | 19 | 1114265 |
| images/forest | 82 | 298543 |
| images/girls | 20 | 157156 |
| images/japanese | 10 | 921953 |
| images/math | 15 | 1202300 |
| images/programming | 4 | 301884 |
| images/science | 10 | 1020202 |
| images/sea | 78 | 304361 |
| images/sky | 61 | 278912 |
| images/wakuwaku_buildings | 48 | 537829 |
| images/wakuwaku_ghosts | 40 | 557361 |

## Organization rules
- Keep runtime files at root until all references can be verified.
- New images belong in the existing subject or semantic folders; avoid new loose images in images/.
- Preserve source sheets and retired assets in archive only after verifying references in app.js, materials.js, image-links.js, CSS, service worker and build scripts.
- image-catalog.json is an inventory snapshot. additionalMapping=false does not mean unused.
- Do not delete visually similar assets without inspection.

## Runtime
index.html, app.js, materials.js, analysis.js, image-links.js, style.css, sw.js, manifest.json, icon.png.
