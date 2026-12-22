# Model work from a short request

Proposed workflow for [PROFILE-0023](../profiles/PROFILE-0023.md). Use the eight [approved defaults](../design/Design-Decisions.md) only in scope. Functional requirements and existing approvals govern. Matched private renders and protection of approved geometry are project defaults 7 and 8. The specific camera recipe and geometry suggestions remain recommendations.

1. Identify the part and job. Separate recognisable silhouette, information, support, hit testing and movement. Record the latest working revision and protected features.
2. Expand [profile parents](../index/profiles.json). Use [PROFILE-0024](../profiles/PROFILE-0024.md) for faces and outfits. Keep interaction and food state requirements even for a visual edit.
3. Choose the closest [feature](README.md) by motion, attachment, size and viewing distance. Pick a second comparator only to resolve a meaningful difference.
4. Retrieve its [mesh row](measurements.tsv), [customer slot](../index/customers.json) or [instance](../index/model-bindings.json). Reopen eligible assets only for a missing measure, changed build or the geometry needed to render. Record the exact gap.
5. Prefer a matching installed reference when safe. A MeshFilter slot can be referenced unchanged. An island inside a head is not a slot. Check readability, UV seams, open boundaries, normals and material order before adapting an owned copy locally. If access, fit or rights are uncertain, build original geometry from measurements. Do not ship native buffers.
6. Match support plane, core width, silhouette and taper first. Then match shading boundaries, UV gradients and slot tint. Compare density at the same scale. Do not add polygons just to equal a count.
7. Preserve approved parts. Compare transforms, topology, UVs and materials outside the edit, including reciprocal pivot offsets. Keep visual geometry separate from selection and collision. Confirm no changed method or behaviour outside scope.
8. Render the actual candidate and original privately. Include front, side, back, three-quarter, wireframe and a targeted close-up. If geometry is unavailable, request only the missing working model. Mark the comparison pending.
9. Overlay aligned silhouettes and compare the native neighbour at equal scale. Identify where an edge, colour transition or gap changes. Inspect small views before enlarging. Separately fitted prop cells show construction only.
10. Show matched options for unresolved subjective changes with consequences and one recommendation. Obtain approval before treating a new artistic choice as settled.
11. Run [acceptance checks](../templates/testing.md) in context. Preserve prior working behaviour. Record build, mesh keys, evidence, deviations, tests run and open questions. Keep native renders private.

## Repeatable private comparison

The Phase 13 static study combined body, arms, head and selected eye slots at imported coordinates, +Y up and +Z facing the viewer. Orthographic customer cells use 366 × 450 pixels, 150 pixels per unit, target (0,1.1,0), yaw 0°, 90°, 180° and 35°, pitch 0°. For detail crops lock target and scale across candidates. Include a visible triangle pass at 35°. Render at twice each dimension then downsample. For props use the same composed scale and align support planes across comparisons.

For the study preview, sample repeated UV0 at nearest texel, use the label texture where bound and multiply RGB by 0.59 + 0.49 × max(0, dot(interpolated view normal, (−0.42,0.66,0.62))). Two-sided depth test, no tint, shadows or post-processing. These are comparison settings only. Recheck material slots in Unity.

Level1 Camera 4057 First Person Camera serializes field of view 100°, initial position (5,2.5,8). The static distance study assumes vertical FOV 100° at 1080 px height, centre Y 1.05, yaw 15°, distance 3 and 6 units. These are chosen distances, not measured player positions. Check actual FOV, eye height, occlusion, lighting and motion at service. Do not infer approval from a still.

## Prompt starters

- “Create a new customer based on [species]. Keep [identity and eligibility]. Compare proportions with the nearest native breed.”
- “Make the horns rounder. Keep their roots and the rest of the head unchanged.”
- “Add a hoodie to [character]. Compare the raised and lowered fit if the choice affects the ears.”
- “Create [ingredient]. Show it in stock, prepared and stacked beside [food].”
- “Make a [prop] for [location]. Keep the grip and support clear.”
- “Refine [part] on the latest working model. Preserve [approved features].”
- “Make this look more vanilla. Review it first and show the smallest changes that address measurable differences.”
