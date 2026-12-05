# Finish the bm25 control on the R23 sample with the official route: answer+judge exactly as runner does.
import sys, json, glob, time, urllib.request, statistics, concurrent.futures as cf
sys.path.insert(0, "/harness")
from bench22 import runner as R, scoring
from bench22.release import load_items, jl
r23 = json.load(open("/r23.json"))
d = glob.glob("/run/runs/bench22/sealedref/*/sealed")[0]
ctx = {x["id"]: x for x in jl(d + "/contexts.jsonl")}
ours = {x["id"]: x for x in jl(d + "/judgments.jsonl")}
items = {i["id"]: i for i in load_items("/data")}
todo = [k for k, v in r23.items() if "passed" in v and k not in ours]
OK = open("/keys/deepseek-official.key").read().strip()
def call(content):
    b = dict(model="deepseek-flash", messages=[{"role": "user", "content": content}], temperature=0, max_tokens=700, thinking={"type": "disabled"})
    for a in range(6):
        try:
            req = urllib.request.Request("https://api.deepseek.com/chat/completions", data=json.dumps(b, ensure_ascii=False).encode(),
                                         headers={"Authorization": "Bearer " + OK, "Content-Type": "application/json"})
            return json.load(urllib.request.urlopen(req, timeout=300))["choices"][0]["message"].get("content") or ""
        except Exception as e:
            err = e; time.sleep(2 ** a)
    raise err
def one(k):
    it, c = items[k], ctx[k]
    ans = call(c["prompt"] + f"\n\n【现在】{it['now']}\n用户：{it['question']}")
    j = None
    for _ in range(3):
        try:
            j = R.parse_json(call(R.judge_prompt(it, ans))); break
        except ValueError:
            pass
    j = j or {"required": [], "reason": "judge-format-failure"}
    return k, scoring.judge_pass(j), scoring.points(j)
with cf.ThreadPoolExecutor(24) as ex:
    res = {k: {"pass": p, "points": pt} for k, p, pt in ex.map(one, todo)}
for k, v in ours.items():
    res.setdefault(k, {"pass": v["pass"], "points": v["points"]})
ids = [k for k, v in r23.items() if "passed" in v]
for per in ("M01", "M02"):
    s = [k for k in ids if k.startswith(per)]
    print(per, len(s), "pass R23 %.3f ours %.3f" % (sum(r23[k]["passed"] for k in s) / len(s), sum(res[k]["pass"] for k in s) / len(s)),
          "points R23 %.3f ours %.3f" % (statistics.mean(r23[k]["points"] for k in s), statistics.mean(res[k]["points"] for k in s)),
          "agree %.3f" % (sum(r23[k]["passed"] == res[k]["pass"] for k in s) / len(s)))
print("new official calls for", len(todo), "items")
