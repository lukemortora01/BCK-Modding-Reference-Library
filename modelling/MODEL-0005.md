# MODEL-0005 — Atlas colours, surface response and light

BCK-80c15acf · [Native measurements and method](README.md) · [Mesh rows](measurements.tsv). Feature names are visual interpretations of static renders. Checks are proposed. No gameplay tests.

Search terms include match the palette, shader, colours, color, roughness, smoothness, specular, texture atlas, vertex colours, transparency.

## Read the complete material chain

Static resources.assets saved properties. Follow [renderer bindings](../index/model-bindings.json) before using a swatch. Sharedassets1 filters s19767, s17854 and s20762 use material r56 on the sampled customer prefab. Dynamic overrides remain unverified.

| Material | Main texture | Saved RGB multiplier | Example |
| --- | --- | --- | --- |
| r56 Template | r264 RestaurantTemplate, 1024² | 1 | Dog comparison, tablet r537, crate r898 |
| r63 TemplateMid | r264, 1024² | 0.75 | MidMeat r583 via r3663 |
| r47 CardboxIcons | r319, 512² | 1 | r904 carton |
| r48 ClothIcons | r349, 512² | 1 | r905 shirt |
| r54 SauceBottleLabels | r395, 512² | 1 | r548 BbqBottle |

These five use Standard 1014, opaque mode 0, alpha 1, _Metallic 0 and _Glossiness 0. Only _MainTex has a nonzero texture pointer. No assigned normal or metallic map in these samples. Template saves _SpecularHighlights and _GlossyReflections at 1. Zero smoothness alone does not establish zero specular response or an independently authored roughness value. Check [DESIGN-0002](../design/DESIGN-0002.md) for TemplateDark, three alpha variants, outline passes and warm light records.

## Diagnose a colour mismatch

1. Compare the unlit UV assignment. Dog eyes r732 sample 4d4d4d. Sayu r735 samples 9974b2 and fcd465. r422 body vertices occupy two cells when binning UV0 by floor(UV × 8), (2,2) and (4,4). The front belly break reads without a separate belly renderer. These are atlas observations, not prescribed paint values.
2. Check channel presence before painting. 18 of 443 mesh rows have a vertex colour stream. Every decoded value in those streams was white RGBA (255 each). r461 has none. Retain UV splits, tint and per-slot assignments rather than relying on vertex painting.
3. Inspect the same surface under a neutral comparison light and in two kitchens. Separate texture changes from a darker material, interpolated normals, view-dependent highlights and outline. Inspect edges at reduced resolution for gradient bleed. r548 has three submeshes but two material bindings. Verify effective draw order before reproducing label passes.
4. **Inference.** Gradients on broad surfaces, varying normals and compact curved borders can give a soft read without extra microgeometry. Compare a flat unlit view with a shaded turn. Avoid added grain, normal noise or polished highlights unless a matching object warrants them.

**Pass** when state and material boundaries remain legible under both lights, transparency sorts front and back, label faces stay readable and adjacent objects keep their original tint. Never edit shared materials in place. Verify shader variants, runtime recolouring and actual colour space separately.
