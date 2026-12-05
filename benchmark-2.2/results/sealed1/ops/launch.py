# In-container launcher: register the entry into bench22.systems.REGISTRY, then run bench22.runner / bench22.natural unchanged.
import os, runpy, sys
sys.path.insert(0, "/work/harness")
import bench22.systems as systems
# Keep the evaluator token out of the environment the entry (and any subprocess it starts) can see;
# only Gateway objects the evaluator builds with evaluator=True get it.
_TOK = os.environ.pop("BENCH22_EVAL_TOKEN", "")
_orig_init = systems.Gateway.__init__
def _gw_init(self, *a, evaluator=False, **k):
    _orig_init(self, *a, evaluator=False, **k)
    self.token = _TOK if evaluator else ""
systems.Gateway.__init__ = _gw_init
reg = "/cfg/register.py"
exec(compile(open(reg, encoding="utf-8").read(), reg, "exec"), {"systems": systems, "REGISTRY": systems.REGISTRY, "__name__": "bench22_entry_register"})
mod = sys.argv[1]                      # runner | natural | probe
if mod == "probe":
    sys.argv = ["/ops/probe_q.py"] + sys.argv[2:]
    runpy.run_path("/ops/probe_q.py", run_name="__main__")
    sys.exit(0)
sys.argv = ["bench22." + mod] + sys.argv[2:]
runpy.run_module("bench22." + mod, run_name="__main__", alter_sys=True)
