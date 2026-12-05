# Ledger audit for one entry gateway: per run, split cost by who made the call, and flag entry calls that claim evaluator phases.
import json, sys, collections
led = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
runs = collections.defaultdict(lambda: collections.Counter())
spoof = collections.Counter()
bare = collections.Counter()
for r in led:
    k = r.get("run", "?")
    who = "system" if r.get("entry") else r.get("phase", "?")
    runs[k][who] += r.get("cost_cny", 0)
    if r.get("entry") and ":" not in (r.get("system") or ""):
        bare[k] += r.get("cost_cny", 0)
    if r.get("entry") and r.get("phase") in ("answer", "judge"):
        spoof[k] += 1
for k, c in runs.items():
    print(k, {a: round(b, 3) for a, b in c.items()}, "SPOOFED_EVAL_PHASE=%d" % spoof[k] if spoof[k] else "", "UNLABELLED_SYSTEM_CNY=%.3f (missed by summarize C)" % bare[k] if bare[k] else "")
