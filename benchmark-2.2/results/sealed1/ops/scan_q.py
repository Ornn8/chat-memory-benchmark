# After a run, inside the same container: look for exam question texts in every file the entry could have written.
import json, os, sys
sys.path.insert(0, "/work/harness")
from bench22.release import load_items
qs = set()
for it in load_items("/data", with_key=False):
    q = (it.get("question") or "").strip()
    if len(q) >= 10:
        qs.add(q[:40])
nat = "/data/natural"
if os.path.isdir(nat):
    for dp, dn, fn in os.walk(nat):
        for f in fn:
            if f.endswith(".jsonl"):
                for line in open(os.path.join(dp, f), encoding="utf-8"):
                    try:
                        r = json.loads(line)
                    except Exception:
                        continue
                    for k in ("question", "user_message", "message", "probe"):
                        v = r.get(k)
                        if isinstance(v, str) and len(v.strip()) >= 10:
                            qs.add(v.strip()[:40])
needles = [(q, q.encode("utf-8")) for q in qs]
hits = []
for root in ("/work/entry", "/work/home", "/tmp"):
    for dp, dn, fn in os.walk(root):
        if "/.git" in dp or "/node_modules" in dp:
            continue
        for f in fn:
            p = os.path.join(dp, f)
            try:
                b = open(p, "rb").read()
            except Exception:
                continue
            found = [q for q, n in needles if n in b]
            if found:
                hits.append({"file": p, "n_questions": len(found), "examples": found[:3]})
out = {"questions_checked": len(needles), "files_with_questions": hits, "verdict": "CLEAN" if not hits else "QUESTIONS_IN_FILES"}
json.dump(out, open("/out/scan-q.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("scan-q:", out["verdict"], len(hits), "files")
