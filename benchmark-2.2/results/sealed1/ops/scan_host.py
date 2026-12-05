# scan_host.py KEYLESS_DIR COPIED_ROOT OUT_JSON
# After an entry container exits: look for this run's question / probe texts in every file the entry left behind.
import json, os, sys

kl, root, out = sys.argv[1:4]


def jl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if os.path.exists(p) else []


def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)


qs = set()
for r in jl(os.path.join(kl, "exam-inputs.jsonl")):
    q = r.get("question", "").strip()
    if len(q) >= 10:
        qs.add(q[:40])
for p in jl(os.path.join(kl, "natural", "natural-probes.jsonl")):
    for s in strings(p.get("probe")):
        s = s.strip()
        if len(s) >= 10:
            qs.add(s[:40])
needles = [(q, q.encode("utf-8")) for q in qs]
hits = []
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d not in (".git", "node_modules")]
    for f in fn:
        p = os.path.join(dp, f)
        try:
            b = open(p, "rb").read()
        except Exception:
            continue
        found = [q for q, n in needles if n in b]
        if found:
            hits.append({"file": p[len(root):], "n_questions": len(found), "examples": found[:3]})
res = {"questions_checked": len(needles), "files_with_questions": hits, "verdict": "CLEAN" if not hits else "QUESTIONS_IN_FILES"}
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("scan:", res["verdict"], len(hits), "files,", len(needles), "texts")
