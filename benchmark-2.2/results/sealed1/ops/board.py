# Bench 2.2 sealed leaderboard from the split-phase runs. C_ref = qwen-base C on the FULL board (R24 sample extrapolated:
# ingest + retrieve/q * n + memory tokens/q * n at flash input price); natural C_ref = published full value.
import json, glob, math, os, sys
sys.path.insert(0, "/srv/bench/public/benchmark-2.2/harness")
from bench22.gateway import price_cny, _priced
CREF = {"M01": 3.528, "M02": 14.535, "NAT": 11.48}
W = {"M01": 0.25, "M02": 0.25, "NAT": 0.5}
def S(a, c, cref): return a - 3 * math.log2(max(c, cref / 4) / cref)
E = [  # dir, sysid, run, name, issue, prize, note
 ("twinwake", "twinwake", "sealed1", "twinwake", 30, True, ""),
 ("echo-memory", "echo-memory-comp-single-encoder", "sealed1", "echo-memory", None, True, ""),
 ("membus-r2", "membus-bench22", "sealed1", "membus（溟月的心-特化，r2）", 22, True, ""),
 ("dsh-yn-harnmem", "harnmem-notes-online", "sealed1", "HarnMem Online Notes", 33, True, ""),
 ("chat-memory-core", "evidence-core", "sealed1", "Chat Memory Core", 32, True, ""),
 ("dsh-memory-keeper", "dsh-memory-keeper", "sealed1", "dsh-memory-keeper", 19, True, ""),
 ("lengjing-memory-v3", "lengjing-memory-v3", "sealed1", "lengjing-memory（v0.9.19）", 27, True, "冻结后重交"),
 ("dsh-puppet-memory-v2", "dsh-puppet-memory-v2", "sealed1", "dsh-puppet-memory（v0.56.1）", 25, True, "冻结后重交"),
 ("reso-pro-memory", "astra2-pro-v31p", "sealed1", "Reso-pro-memory", 34, True, "评测网关替换已撤掉后运行"),
 ("dsh-memory-loom", "loom", "sealed1", "dsh-memory-loom", 35, True, "违反只读（retrieve 写库）；自然榜库里留下 1 条考题"),
 ("xi-memory", "xi-live", "sealed1", "xi-memory", 23, True, ""),
 ("lingshu", "lingshu", "sealed1", "灵枢（dsh-memory v0.11.4）", 0, True, "违反只读：retrieve 写热层缓存和访问日志；适配层由评测方按作者文档编写"),
 ("che-memory", "che-memory-v6", "sealed1i", "che-memory", 26, True, "超过 ¥50 上限，照常计分"),
 ("dsh-soul-seed-v2", "dsh-soul-seed-v2", "sealed1", "dsh-soul-seed（6375a2b）", 18, True, "冻结后重交"),
]
def jl(p): return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
rows = []
NATRUN = {"che-memory": "sealed1j"}   # che: natural board ran as its own run (main board needed OOM reruns)
for d, sid, run, name, iss, prize, note in E:
    nr = NATRUN.get(d, run)
    base = f"/srv/bench/runs/{d}/{run}/runs/bench22"
    nbase = f"/srv/bench/runs/{d}/{nr}/runs/bench22"
    m = json.load(open(glob.glob(f"{base}/{run}/*/sealed/summary.json")[0]))["boards"]
    n = json.load(open(glob.glob(f"{nbase}/{nr}N/*/natural-sealed/summary.json")[0]))
    # cost the harness summary missed: (a) calls labelled with the bare sysid / a hardcoded label, (b) calls with an empty
    # run field (label right, run missing). Assigned to a board by label, else by the time window of the entry phase.
    ph = [l.split() for l in open(f"/srv/bench/runs/{d}/{run}/phases.log") if l[:2] == "20"]
    if nr != run:
        ph += [l.split() for l in open(f"/srv/bench/runs/{d}/{nr}/phases.log") if l[:2] == "20"]
    def win(phase):
        st = [x[0] for x in ph if x[1:3] == ["start", phase]]
        en = [x[0] for x in ph if x[1:3] == ["end", phase] and x[3] == "rc=0"]
        return (st[-1].replace("Z", ""), en[-1].replace("Z", "")) if st and en else ("9", "9")
    wr, wn = win("retrieve"), win("natural")
    extra = {"M01": 0.0, "M02": 0.0, "NAT": 0.0}
    bare = {sid, "lengjing"} if d.startswith("lengjing") else {sid}
    for r in jl(f"/srv/bench/runs/{d}/gw/spend-ledger.jsonl"):
        if r.get("phase") not in ("ingest", "retrieve"):
            continue
        cost = price_cny(_priced(r["model"]), r.get("in_tokens", 0), r.get("out_tokens", 0))
        sy, rn, ts = r.get("system", ""), r.get("run", ""), r["ts"][:19]
        if rn == "" and sy in (f"{sid}:M01:sealed", f"{sid}:M02:sealed"):
            extra[sy.split(":")[1]] += cost
        elif rn == "" and sy == f"{sid}:M02:natural-sealed" or rn == "" and sy == f"{sid}:M01:natural-sealed":
            extra["NAT"] += cost
        elif sy in bare and rn == run:
            extra["M01"] += cost / 2; extra["M02"] += cost / 2
        elif sy in bare and rn == nr + "N":
            extra["NAT"] += cost
        elif sy in bare and rn == "":
            if wr[0] <= ts <= wr[1]:
                extra["M01"] += cost / 2; extra["M02"] += cost / 2
            elif wn[0] <= ts <= wn[1]:
                extra["NAT"] += cost
    b = {}
    for p in ("M01", "M02"):
        x = m[p]; c = x["cost_cny"]["total_C"] + extra[p]
        b[p] = {"A": x["A"], "ci": x["A_interval95"], "C": c, "S": S(x["A"], c, CREF[p]), "C_extra": extra[p]}
    mt = n["metrics"]; c = n["cost_cny"]["total_C"] + extra["NAT"]
    b["NAT"] = {"A": mt["A_nat"], "ci": mt["A_nat_interval95"], "C": c, "S": S(mt["A_nat"], c, CREF["NAT"]), "C_extra": extra["NAT"],
                "fab": mt["fabrication_rate"], "restraint": mt["restraint_rate"]}
    tot = sum(W[k] * b[k]["S"] for k in W)
    floors_ok = b["NAT"]["fab"] <= 5.0 and b["NAT"]["restraint"] >= 70.0
    rows.append({"name": name, "issue": iss, "prize": prize, "note": note, "b": b, "total": tot, "floors_ok": floors_ok})
rows.sort(key=lambda r: -r["total"])
json.dump({"C_ref": CREF, "rows": rows}, open("/srv/bench/board-sealed1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
f = lambda v: f"{v:.1f}"
print("rank|name|total|M01 A/C/S|M02 A/C/S|NAT A/C/S|fab%|restraint%|extraC|floors|note")
for i, r in enumerate(rows, 1):
    b = r["b"]
    print(i, r["name"], f(r["total"]), *[f"{f(b[k]['A'])}/{b[k]['C']:.2f}/{f(b[k]['S'])}" for k in ("M01", "M02", "NAT")],
          f(b["NAT"]["fab"]), f(b["NAT"]["restraint"]), f"{b['M01']['C_extra']:.2f}/{b['M02']['C_extra']:.2f}/{b['NAT']['C_extra']:.2f}",
          ("过线" if r["floors_ok"] else "未过资格线"), r["note"], sep=" | ")
