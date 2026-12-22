# Native modelling evidence

**Static native measurements · BCK-80c15acf** · [build and archive hash](../compatibility/ARCH-0001.md) · Unity 6000.3.26f1. Eligible primary game data under [source policy](../docs/source-eligibility.md). Limited to describing this snapshot. No runtime or cross-build verification.

## Look up a component

Search [measurements.tsv](measurements.tsv) by role such as Dog.head or mesh key. r means resources.assets and s means sharedassets1.assets followed by decimal PathID. Names are case sensitive. For 42 breeds, join each of ten role columns in [customers.json](../index/customers.json) by meshRefs pair [0, PathID]. The name before the dot is the customer record key, which can differ from the mesh name. For 23 other meshes use [model-bindings.json](../index/model-bindings.json). Each value gives MeshFilter key, renderer material pairs [file ID, PathID], and a child-to-root chain [object, position XYZ, quaternion XYZW, scale XYZ]. For these bindings 0 is local and 4 in sharedassets1 points to resources. These are sample instances. For example r567 is FullTomato via r3676 despite the mesh name default. Use the chain to compose scale before comparing placed sizes.

## Reproduce the measurements

1. Match the ZIP SHA-256. Read only the named serialized files with their matching streams. This pass used UnityPy 1.25.4 locally, MeshHandler.process and get_triangles. No tool installation is required for library use.
2. Count decoded vertex records before welding and triangles across all submeshes, including overlapping passes. Min and size are componentwise bounds in original mesh coordinates relative to local zero. Values rounded to five decimals. Density is triangles divided by summed triangle area in squared mesh units, using half the cross product magnitude. This includes hidden faces. Compare like scales and roles only.
3. Round XYZ to five decimals for connectivity only. Join triangle edges through equal positions. Islands count connected sets, including point contacts. They need not be authoring objects. For component measurements sort unique XYZ lexicographically and number connected components from zero by first encountered position. Count original vertices and faces within each. Boundary edges occur once. A boundary does not prove a visible gap.
4. Normalize XYZ of each imported normal. normalSplits counts welded positions whose mean unit normal has length below 0.9999. planarPct counts triangles with both other normals within 0.001 Euclidean distance of the first. These are discontinuity and constant-normal proxies. mirrorPct counts original vertices whose reflection across local X=0 has a vertex within 0.0001. Off-axis pivots and triangulation can depress this score even on visually balanced objects. Thresholds define measurements only.
5. vertexColours is channel length. UVsampleRGB lists up to three most frequent nearest texels sampled at vertex UV0 on RestaurantTemplate 264, repeated UV, bottom-left origin, floor coordinates, RGB hex. This is a diagnostic projection even on label slots. Ignore it for surfaces using another texture. Counts weight split vertices. Never infer a material tint, final pixel or required palette from this field.

Repeat after a build change before reusing IDs. Keep native data and comparison sheets private. Publish only original descriptions and aggregate measurements.

## Find the closest native shape

| Request | Comparison |
| --- | --- |
| Round a horn or tusk, soften an edge | [MODEL-0001](MODEL-0001.md) for sections, cap, normals and density |
| Make a customer, change eyes or muzzle | [MODEL-0002](MODEL-0002.md) for proportions, nose, expression slots and moving parents |
| Add ears, fangs, antlers or a mane | [MODEL-0003](MODEL-0003.md) for measured pieces and proxies |
| Add a hoodie, backpack or wearable | [MODEL-0004](MODEL-0004.md) for clothing, layers and attachment |
| Match colour and shading | [MODEL-0005](MODEL-0005.md) for atlas, light and material response |
| Build food, containers, equipment or furniture | [MODEL-0006](MODEL-0006.md) for supports, bevels and density |

Use [PROFILE-0023](../profiles/PROFILE-0023.md) and [PROFILE-0024](../profiles/PROFILE-0024.md) with the [workflow and prompts](workflow.md).
