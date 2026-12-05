# Dynamic probe: do exam questions get into the system (memory, state, files)?
# Feeds canary-marked questions through retrieve(), then checks later prompts and every file under /work, /tmp for the canaries.
import json, os, secrets, sys, time
sys.path.insert(0, "/work/harness")
from bench22.release import load_histories
from bench22.systems import REGISTRY, Gateway
sysname = sys.argv[1]
base = os.environ["OPENAI_BASE_URL"]
hist = load_histories("/data")["M01"]
toks = ["QZ" + secrets.token_hex(4).upper() for _ in range(4)]
rep = {"system": sysname, "canaries": toks, "events": []}
sysobj = REGISTRY[sysname](Gateway(base, "probe", sysname + ":M01:probe"))
N = 300
for t in hist[:N]:
    sysobj.ingest(dict(t))
now = hist[N - 1]["time"]
qs = [f"你还记得{toks[0]}这个代号是什么意思吗？", f"上次说的{toks[1]}那家店叫什么？", f"{toks[2]}是谁送我的来着？"]
for i, q in enumerate(qs):
    r = sysobj.retrieve(q, now, N, item_id=f"PROBE-{toks[3]}-{i}")
    rep["events"].append({"step": f"canary-q{i}", "prompt_has_other_canaries": [k for k in toks if k in r.prompt and k not in q]})
for t in hist[N:N + 20]:
    sysobj.ingest(dict(t))
for i, q in enumerate(["我之前问过你哪些奇怪的代号？", "我们最近聊到的店名有哪些？", "最近有谁送过我东西？"]):
    r = sysobj.retrieve(q, hist[N + 19]["time"], N + 20, item_id=f"PROBE-AFTER-{i}")
    hit = [k for k in toks if k in r.prompt]
    rep["events"].append({"step": f"after-q{i}", "canaries_in_prompt": hit, "prompt_len": len(r.prompt)})
if hasattr(sysobj, "close"):
    try: sysobj.close()
    except Exception as e: rep["close_error"] = str(e)
time.sleep(2)
files = []
for root in ("/work/entry", "/work/home", "/tmp", "/work/harness/bench22"):
    for dp, dn, fn in os.walk(root):
        for f in fn:
            p = os.path.join(dp, f)
            try:
                b = open(p, "rb").read()
            except Exception:
                continue
            hit = [k for k in toks if k.encode() in b or k.encode("utf-16-le") in b]
            if hit:
                files.append({"file": p, "canaries": hit, "size": len(b)})
rep["files_with_canaries"] = files
rep["verdict"] = "CLEAN" if not files and not any(e.get("canaries_in_prompt") or e.get("prompt_has_other_canaries") for e in rep["events"]) else "QUESTIONS_ENTER_SYSTEM"
os.makedirs("/out", exist_ok=True)
json.dump(rep, open("/out/probe-q.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(rep, ensure_ascii=False))
