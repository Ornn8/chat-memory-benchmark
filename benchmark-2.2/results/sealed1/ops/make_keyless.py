# make_keyless.py SRC DST SPLIT(dev|sealed): the only data an entry container ever gets for one run.
# Histories + manifest + this split's question rows + {id, split} stubs. No rubrics, answers or reference replies.
import json, os, shutil, sys

src, dst, split = sys.argv[1:4]
main_split = "test" if split == "sealed" else "dev"


def jl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def wjl(p, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


shutil.rmtree(dst, ignore_errors=True)
os.makedirs(dst)
shutil.copy(os.path.join(src, "manifest.json"), dst)
shutil.copytree(os.path.join(src, "histories"), os.path.join(dst, "histories"))
key = {k["id"]: k for k in jl(os.path.join(src, "review-only", "answer-key.jsonl"))}
ids = {i for i, k in key.items() if k.get("split") == main_split}
exam = [r for r in jl(os.path.join(src, "exam-inputs.jsonl")) if r["id"] in ids]
wjl(os.path.join(dst, "exam-inputs.jsonl"), exam)
wjl(os.path.join(dst, "review-only", "answer-key.jsonl"), [{"id": i, "split": main_split} for i in sorted(ids)])
nat = os.path.join(src, "natural")
sfx = "" if os.path.exists(os.path.join(nat, "natural-probes.jsonl")) else "-dev"
probes = [p for p in jl(os.path.join(nat, f"natural-probes{sfx}.jsonl")) if p["split"] == split]
nk = {k["id"]: k for k in jl(os.path.join(nat, f"natural-key{sfx}.jsonl"))}
wjl(os.path.join(dst, "natural", "natural-probes.jsonl"), probes)
wjl(os.path.join(dst, "natural", "natural-key.jsonl"), [{"id": p["id"], "class": nk[p["id"]]["class"], "split": split} for p in probes])
print(f"keyless {split}: {len(exam)} main questions, {len(probes)} natural probes -> {dst}")
