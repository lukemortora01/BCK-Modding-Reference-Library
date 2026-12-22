# MODEL-0003 — Ears, antlers, hair and decorative anatomy

BCK-80c15acf · [Native measurements and method](README.md) · [Mesh rows](measurements.tsv). Feature names are visual interpretations of static renders. Checks are proposed. No gameplay tests.

Search terms include create a mane, add a mane, hair tuft, rounded ears, reindeer antlers, fangs, belly markings, asymmetry.

## Feature catalogue

Measured extents are XYZ envelopes, including tilt. The Z extent is a depth proxy only. Use a local cross-section for wall thickness before manufacturing a shell.

| Goal | Native locator and dimensions | Proposed construction and check |
| --- | --- | --- |
| Hanging ear | Dog r461 island 5, 232 triangles, 0.479 × 0.754 × 0.460 | Start wide near the skull and curve down the cheek. Check head turns against shoulders. 32 of 123 welded ear points are inside the skull convex hull. |
| Rounded ear | Bear r443 island 4, 106 triangles, 0.407 × 0.407 × 0.219 | Compare rim and inset in profile. Keep the low rounded outer arc readable. |
| Upright ear | Wolf r459 island 3, 167 triangles, 0.435 × 0.659 × 0.491 | Preserve a broad root and inset colour. Fox r452 has only two head islands including its muzzle. Its ears cannot simply be selected as disconnected pieces. |
| Branching antler | Reindeer r437 island 6, 126 triangles, 67 welded positions, 0.519 × 0.367 × 0.324, six boundary edges | Branch the silhouette and separate the tips. Keep clear of ear island 7 and asymmetric hanging ornaments on the opposite side (islands 1 and 2). Use [MODEL-0001](MODEL-0001.md) for a single horn. |
| Small tooth | Buffpup r435 island 4, 9 welded positions, 14 triangles, 0.085 × 0.080 × 0.086, entirely negative X | The pale point reads as a fang. Check lower lip overlap from below. Mirroring it is an artistic choice. Boar tusks are much larger. |
| Hair or crest | Corgicam r451 island 6, 100 triangles, 0.360 × 0.477 × 0.887, centre X +0.058 | Use a small number of broad directional locks. Compare the darker continuous crown of Boar r440 island 1. Avoid individual strands. |
| Mane or bib | Minotaur r900 island 1, 157 triangles, 0.391 × 0.322 × 0.423 | A chest tuft is a proxy for a mane. No complete neck mane verified. Decide which mass follows the head and which stays with the chest. Test opposite turns. |
| Cheek spots and belly | Corgicam r451 islands 9–11 each 36 triangles, widths 0.053–0.061. Body r422 island 0 spans 0.676 × 0.726 × 0.700 | Small raised dots and a broad belly colour break serve distinct roles. Try a UV boundary first for a flat mark. Inspect seams at grazing angles. |

**Review.** Mirror a construction guide, then compare landmarks independently. r466 head has 100% mirror matches but r437 only 78.6%. A one-sided ornament is visible. The score alone cannot establish intentional asymmetry. Keep characteristic differences when approved. Avoid randomising paired socket placement or copying a unique identity. Check reduced-size outline, unobstructed eyes, hat clearance and shading across the root. Exact artistic intent remains unknown.

## Ear sections

Intersect a line parallel to Z through the centre of each island’s XY bounds with the triangles of that island only. Use the rounded points from the method page. Solve XY barycentric weights, skip projected determinants below 1e−10 in magnitude, retain nonnegative weights and interpolate Z. These examples each yield two hits.

| Ear | XY sample | Back to front Z | Local depth |
| --- | --- | --- | ---: |
| Dog | 0.45514, 1.14253 | −0.08341 to 0.09657 | 0.1800 |
| Bear | 0.37149, 1.45447 | −0.14725 to 0.01525 | 0.1625 |
| Wolf | 0.29547, 1.53529 | −0.16745 to 0.06798 | 0.2354 |
| Reindeer | 0.58569, 1.45676 | −0.20166 to −0.07640 | 0.1253 |

The Dog ear’s 0.460 total depth includes its sweep. Filling the whole outline to that thickness would obscure the curve. Match the slice and profile together. This is directional thickness at one point, not a minimum wall thickness.
