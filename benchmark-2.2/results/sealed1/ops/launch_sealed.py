# Launcher for split-phase runs (used for sealed runs).
#   retrieve : entry container. Data arrives as a tar on stdin (keyless: questions of this split + histories, no answers).
#              Entry registered BEFORE the data exists; data deleted from disk right before the entry's first construction.
#              Runner does ingest + retrieve only (answer/judge/summarize disabled). No evaluator token in this container.
#   natural  : entry container, natural board `run` (multi-turn needs the answer model inside), same keyless/stdin/wipe rules.
#   evaluate : evaluator container, NO entry code. Full keyed dataset at /data. The entry name is bound to a stub whose
#              ingest does nothing; every question already has a context from the retrieve phase, so the runner only answers,
#              judges and summarizes. Also used for `natural judge` / `natural summarize`.
import io, os, runpy, shutil, sys, tarfile, threading

sys.path.insert(0, "/work/harness")
import bench22.systems as systems

_TOK = os.environ.pop("BENCH22_EVAL_TOKEN", "")
_orig_init = systems.Gateway.__init__


def _gw_init(self, *a, evaluator=False, **k):
    _orig_init(self, *a, evaluator=False, **k)
    self.token = _TOK if evaluator else ""


systems.Gateway.__init__ = _gw_init

mode, mod = sys.argv[1], sys.argv[2]          # mode: retrieve | natural | evaluate ; mod: runner | natural
args = sys.argv[3:]
sysid = args[args.index("--system") + 1]
DATA = "/work/data"

if mode in ("retrieve", "natural"):
    before = set(systems.REGISTRY)
    reg = "/cfg/register.py"
    exec(compile(open(reg, encoding="utf-8").read(), reg, "exec"), {"systems": systems, "REGISTRY": systems.REGISTRY, "__name__": "bench22_entry_register"})
    if sysid not in systems.REGISTRY:
        sys.exit(f"entry did not register {sysid}")
    with tarfile.open(fileobj=sys.stdin.buffer, mode="r|") as tf:      # data only now
        tf.extractall(DATA, filter="data")
    wiped = threading.Lock()
    state = {"done": False}

    def wipe():
        with wiped:
            if not state["done"]:
                shutil.rmtree(DATA, ignore_errors=True)
                state["done"] = True
                print("[launch_sealed] data removed from disk before the entry started", flush=True)

    for k in set(systems.REGISTRY) - before | {sysid}:
        f = systems.REGISTRY[k]
        systems.REGISTRY[k] = (lambda f: (lambda gw: (wipe(), f(gw))[1]))(f)
else:
    class Stub:
        def __init__(self, gw):
            pass

        def ingest(self, turn):
            pass

        def retrieve(self, *a, **k):
            raise systems.Unavailable("no context from the retrieve phase")

    systems.REGISTRY[sysid] = Stub

import importlib
m = importlib.import_module("bench22." + mod)       # the same module objects the harness uses, so patches apply
if mode == "retrieve":
    m.answer_and_judge = lambda *a, **k: None
    _orig_rp = m.run_persona
    def _rp(args, release, hist, persona, items, outdir, gw, sample_ids):
        gw.system = f"{args.system}:{persona}:{args.split}"   # label the ingest before the first question too (runner leaves it bare)
        return _orig_rp(args, release, hist, persona, items, outdir, gw, sample_ids)
    m.run_persona = _rp
    m.summarize = lambda *a, **k: {"boards": {}}
sys.argv = ["bench22." + mod] + args
m.main()
