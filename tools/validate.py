"""Read-only checks for the BCK-MRL repository. Python 3.9+ standard library."""
import csv
import json
import math
from hashlib import sha256
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
files = {p.relative_to(root).as_posix(): p for p in root.rglob("*")
         if p.is_file() and ".git" not in p.relative_to(root).parts}
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def read(path):
    return files[path].read_text(encoding="utf-8")


def resolve(origin, target):
    path = (root / origin).parent / unquote(target)
    try:
        return path.resolve().relative_to(root).as_posix()
    except ValueError:
        return "<outside repository>"


required = """LICENSE.md LICENSES/MIT.txt LICENSES/CC-BY-4.0.txt design/Design-Decisions.md
docs/source-eligibility.md investigation/source-exclusions.md index/counts.json
README.md AGENTS.md CONTRIBUTING.md CHANGELOG.md docs/standards.md
docs/quick-start.md docs/licensing.md design/Design-Principles.md design/Lessons-Learned.md
index/glossary.md index/quick.md profiles/common.md compatibility/README.md
investigation/coverage.md investigation/state.md investigation/retrieval.md
project-integration/source-index.md project-integration/chatgpt.md
templates/reference.md templates/feature.md templates/testing.md
.github/pull_request_template.md""".split()
for item in required:
    check(item in files, "missing " + item)
for item in "discovery correction design compatibility version profile".split():
    check(f".github/ISSUE_TEMPLATE/{item}.md" in files, "missing template " + item)

links = 0
for name, path in files.items():
    check(path.suffix.lower() not in {".dll", ".exe", ".zip", ".assets", ".wav", ".fbx", ".unitypackage"},
          "review unexpected binary " + name)
    if not name.endswith(".md"):
        continue
    for target in re.findall(r"\]\(([^)\s]+)\)", read(name)):
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path:
            continue
        links += 1
        check(not url.path.startswith("/") and resolve(name, url.path) in files,
              f"{name} missing relative destination {target}")


# The register is the only identifier exception. Review changes to its digest
# alongside the exact diff. Normalize line endings via read_text.
register = "investigation/source-exclusions.md"
policy = read(register)
expected_digest = "a2299fcc5516548794f639609471d47508d719a06c4c862dc56591bf48fd572c"
check(sha256(policy.encode("utf-8")).hexdigest() == expected_digest, "review exclusion register change")
rows = [line.strip("|").split("|") for line in policy.splitlines() if line.startswith("| ") and ".zip |" in line]
check(len(rows) == 4, "permanent exclusions incomplete")


def compact(value):
    return re.sub(r"[^a-z0-9]", "", unquote(value).casefold())


blocked = set()
for archive, assembly, namespace, aliases in rows:
    for value in (archive, Path(archive.strip()).stem, assembly, namespace, *aliases.split(",")):
        blocked.add(compact(value))
retired = re.search(r"report path is " + chr(96) + r"([^" + chr(96) + r"]+)", policy)
check(bool(retired), "missing retired path")
if retired:
    blocked.add(compact(Path(retired.group(1)).stem))
for name in files:
    if name == register:
        continue
    check(not any(item in compact(name) for item in blocked), "restricted filename " + name)
    try:
        body = read(name)
    except UnicodeDecodeError:
        check(False, "unreviewed non-text file " + name)
        continue
    scan = compact(body)
    check(not any(item in scan for item in blocked), "restricted source or removed page in " + name)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        check(key not in result, "duplicate JSON key " + key)
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("invalid JSON constant " + value)


def strings(value):
    return isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value)


data = {n: json.loads(read(n), object_pairs_hook=unique_object, parse_constant=reject_constant) for n in files if n.endswith(".json")}
refs = data["index/references.json"]["references"]
by_id = {r["id"]: r for r in refs}
check(len(refs) == len(by_id), "duplicate reference ID")
master = read("index/README.md").splitlines()
pages = {}
labels = set("native mod-source tested observed inferred convention proposed unknown".split())
for ref in refs:
    key = ref["id"]
    name = resolve("index/references.json", ref["path"])
    check(re.fullmatch(r"[A-Z]+-\d{4}", key) and name.endswith("/" + key + ".md"), key)
    check(ref["aliases"] and ref["builds"] and ref["evidence"] and
          set(ref["evidence"]) <= labels, key + " missing scope or evidence")
    check(set(ref["related"]) <= by_id.keys(), key + " unresolved relation")
    rows = [line for line in master if line.startswith("| " + key + " |")]
    check(len(rows) == 1 and all(v in rows[0] for v in
          [ref["name"], ref["path"], *ref["aliases"], *ref["evidence"]]), key + " master mismatch")
    pages[key] = read(name)
    check(pages[key].startswith("# " + key + " — " + ref["name"] + "\n"), key + " heading")
for path in files:
    if re.fullmatch(r"[A-Z]+-\d{4}", Path(path).stem) and path.endswith(".md"):
        check(Path(path).stem in by_id and resolve("index/references.json",
              by_id[Path(path).stem]["path"]) == path, "orphan or duplicate " + path)
check(sum(bool(re.match(r"^\| [A-Z]+-\d{4} \|", line)) for line in master) == len(refs),
      "unexpected master rows")


for filename, obj in data.items():
    if filename.startswith("index/"):
        check(obj.get("schemaVersion") == 1, "unknown schema " + filename)
    check(not any(t in compact(json.dumps(obj, ensure_ascii=False)) for t in blocked),
          "restricted decoded JSON in " + filename)
for name in files:
    if name.endswith((".md", ".cs", ".json")):
        missing = set(re.findall(r"\b[A-Z]+-\d{4}\b", read(name))) - by_id.keys()
        check(not missing, "orphan IDs in " + name + " " + str(sorted(missing)))
for ref in refs:
    key = ref["id"]
    for field in ("aliases", "related", "builds", "evidence"):
        entries = ref[field]
        check(strings(entries) and len(entries) == len(set(entries)), key + " invalid " + field)
    check(all(isinstance(ref[v], str) and ref[v].strip() for v in ("id", "name", "path")), key)
    check(set(ref["builds"]) <= {"BCK-80c15acf"}, key + " unregistered build")
    if "native" in ref["evidence"]:
        check(re.search(r"native|BCK-80c15acf", pages[key], re.I), key + " missing native scope")
    if "mod-source" in ref["evidence"]:
        check(re.search(r"\b\d+\.\d+\.\d+|\.cs\b", pages[key]), key + " missing source locator")
    for status, field in (("tested", "testRecord"), ("convention", "approvalRecord")):
        if status in ref["evidence"]:
            check(bool(ref.get(field)) and resolve("index/references.json", ref[field]) in files,
                  key + " missing " + field)
for key in ("AGENTS.md", "CONTRIBUTING.md", "docs/standards.md"):
    check("source-eligibility.md" in read(key), "missing provenance gate in " + key)

graph = data["index/profiles.json"]
parents = {p["id"]: p["inherits"] for p in graph["profiles"]}
check(len(parents) == len(graph["profiles"]) and
      set(parents) == {k for k in by_id if k.startswith("PROFILE-")}, "profile inventory")
check(resolve("index/profiles.json", graph["common"]) in files, "common checklist")


def expand(key, trail=()):
    if key in trail or key not in parents:
        errors.append("invalid inheritance " + str(trail + (key,)))
        return set()
    result = {key}
    for parent in parents[key]:
        result.update(expand(parent, trail + (key,)))
    return result


for key in parents:
    expand(key)
    for field in ["Mandatory", "Recommended default", "Optional", "Choose one", "Dependencies",
                  "Lifecycle", "Compatibility", "Technical acceptance", "Design acceptance",
                  "Clarify only", "DESIGN-", "LESSON-", *parents[key]]:
        check(field in pages[key], key + " missing " + field)

symbols = data["index/symbols.json"]["symbols"]
tokens = set()
members = set()
for s in symbols:
    loc = (s["build"], s["assembly"], s["token"])
    check(loc not in tokens, "duplicate token " + str(loc))
    tokens.add(loc)
    members.add((s["type"], s["identifier"]))
    check(s["referenceId"] in by_id and s["build"] in by_id[s["referenceId"]]["builds"], str(loc))
    check(all(s[k] for k in ("type", "identifier", "signature", "alias", "access", "assembly"))
          and isinstance(s["namespace"], str) and s["identifier"] in s["signature"], str(loc))
    prefix = {"field": "04", "method": "06"}[s["kind"]]
    check(re.fullmatch("0x" + prefix + "[0-9a-fA-F]{6}", s["token"]) and
          (s["kind"] == "field" or s["dispatch"]), "metadata " + str(loc))
for pair in re.findall(r"\| (\w+)\.(\w+)", pages["ARCH-0008"]):
    check(pair in members, "missing patch candidate " + str(pair))
audio = data["index/audio.json"]
cues = {c["cueId"]: c for c in audio["cues"]}
check(len(cues) == len(audio["cues"]), "duplicate cue")
for cue in cues.values():
    check(cue["referenceId"] in by_id, cue["cueId"])
    for use in cue["uses"]:
        check((audio["build"], audio["assembly"], use["token"]) in tokens, use["caller"])
for name in ("ingredients", "customers", "visuals"):
    obj = data["index/" + name + ".json"]
    for key in obj.get("references", [obj.get("referenceId")]):
        check(key in by_id and obj["build"] in by_id[key]["builds"], name + " build or reference")

# Phase 13 evidence joins. No proprietary files are required or expected.
mesh_rows = list(csv.DictReader(read("modelling/measurements.tsv").splitlines(), delimiter="\t"))
meshes = {row["mesh"]: row for row in mesh_rows}
bindings = data["index/model-bindings.json"]
customers = data["index/customers.json"]
check(bindings["build"] == customers["build"] == "BCK-80c15acf", "mesh snapshot")
slots = {}
for customer in customers["customers"]:
    check(len(customer["meshRefs"]) == 10, customer["name"] + " model slots")
    for role, (external, number) in customer["meshRefs"].items():
        key = "r" + str(number)
        check(external == 0 and key not in slots, "review customer mesh mapping " + key)
        slots[key] = customer["name"] + "." + role
check(len(mesh_rows) == len(meshes) == 443 and len(slots) == 420, "mesh inventory")
check(set(meshes) == set(slots) | set(bindings["bindings"]), "model locator coverage")
for key, row in meshes.items():
    check(row["role"] == slots.get(key, row["role"]), key + " role")
    check(all(int(row[f]) > 0 for f in ("vertices", "triangles", "islands", "submeshes")), key)
    for column in ("minXYZ", "sizeXYZ"):
        values = [float(x) for x in row[column].split(",")]
        check(len(values) == 3 and all(math.isfinite(x) for x in values), key + column)
for key, (mf, mats, chain) in bindings["bindings"].items():
    check(mf.startswith(key[0]) and mats and chain and all(
        len(pos) == len(scale) == 3 and len(rot) == 4 for _, pos, rot, scale in chain
    ), key + " binding")
for role in ("PROFILE-0003", "PROFILE-0009", "PROFILE-0021"):
    check("PROFILE-0023" in expand(role), role + " model inheritance")
check("PROFILE-0024" in expand("PROFILE-0021"), "customer fit inheritance")

queries = {
    "make the horns rounder": ("MODEL-0001", "10 → 10 → 10 → 10 → 5 → 1"),
    "create a new customer": ("MODEL-0002", "r461"),
    "create a mane": ("MODEL-0003", "r900"),
    "add a hoodie": ("MODEL-0004", "r474"),
    "match the palette": ("MODEL-0005", "RestaurantTemplate"),
    "new kitchen prop": ("MODEL-0006", "s323"),
    "make this look more vanilla": ("PROFILE-0023", "Render the actual result"),
    "modify a customer feature": ("PROFILE-0024", "both eye groups"),
    "bun pickup sound": ("SFX-0002", "BunArea 11910"),
    "docking scale bounce": ("ANIM-0002", "0.1 / 0.2 OutSine"),
    "new cookable ingredient": ("PROFILE-0009", "thresholds"),
    "new dockable object": ("PROFILE-0003", "receiver"),
    "lifecycle requirements": ("ARCH-0009", "SeasonModelSpawner"),
    "previously rejected design approach": ("LESSON-0001", "0.2.1.1"),
}
for query, (key, marker) in queries.items():
    hits = [r["id"] for r in refs if query in
            [v.casefold() for v in (r["id"], r["name"], *r["aliases"])]]
    check(hits == [key] and marker in pages[key], "retrieval " + query)
check("PROFILE-0019" in expand("PROFILE-0009") and "PROFILE-0008" not in expand("PROFILE-0009"),
      "cookable inheritance")
check({"PROFILE-0001", "PROFILE-0002", "PROFILE-0018"} <= expand("PROFILE-0003"), "dock parents")
bun = cues["SFX-0004/GetFromStorage"]
check(bun["value"] == 19 and len(bun["clips"]) == 8 and
      any(u["caller"].startswith("ItemBox") and u["pitch"] == 1 and not u["bypass"]
          for u in bun["uses"]), "storage evidence")

actual = {"references": len(refs), "symbols": len(symbols), "profiles": len(parents),
          "methods": sum(s["kind"] == "method" for s in symbols),
          "fields": sum(s["kind"] == "field" for s in symbols),
          "lessons": sum(k.startswith("LESSON-") for k in by_id),
          "helpers": sum(k.startswith("HELPER-") for k in by_id)}
check(data["index/counts.json"] == dict(schemaVersion=1, **actual), "inventory count mismatch")

if errors:
    raise SystemExit("\n".join(errors))
print(f"OK: {len(refs)} references, {len(parents)} profiles, {len(tokens)} symbols, "
      f"{len(meshes)} mesh records, {links} local file links, {len(queries)} retrieval checks")
