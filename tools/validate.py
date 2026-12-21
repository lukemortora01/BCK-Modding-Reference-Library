"""Read-only checks for the BCK-MRL repository. Python 3.9+ standard library."""
import json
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


required = """README.md AGENTS.md CONTRIBUTING.md CHANGELOG.md docs/standards.md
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

data = {n: json.loads(read(n)) for n in files if n.endswith(".json")}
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

queries = {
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
if errors:
    raise SystemExit("\n".join(errors))
print(f"OK: {len(refs)} references, {len(parents)} profiles, {len(tokens)} symbols, "
      f"{links} local file links, {len(queries)} retrieval checks")
