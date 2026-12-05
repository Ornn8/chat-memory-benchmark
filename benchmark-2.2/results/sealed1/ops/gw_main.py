# Start the bench22 gateway bound to 0.0.0.0 inside its container (harness code unchanged).
# 12-03: DeepSeek flash calls go to the official API (deepseek-flash, same request: temperature 0, thinking
# disabled) while /keys/official.on exists; any failure there, or the flag removed (balance guard), falls back to
# OpenCode deepseek-v4.1-flash. Ledger/pricing unchanged (priced by the requested model name).
# 12-04: a json_object request without the word json gets one system line 'Reply in json.' (official API requirement).
import argparse, http.server, os, sys, threading
sys.path.insert(0, "/harness")
from bench22 import gateway as g
_TS = http.server.ThreadingHTTPServer
g.ThreadingHTTPServer = lambda addr, h: _TS(("0.0.0.0", addr[1]), h)
OFFICIAL_URL = "https://api.deepseek.com/chat/completions"
g.State.sem["official"] = threading.Semaphore(int(os.environ.get("BENCH22_OFFICIAL_CONCURRENCY", "32")))
_orig_post = g._post
def _post(url, body, provider, extra_headers=None, timeout=300, retries=6):
    if provider == "deepseek" and url == g.DEEPSEEK_URL and os.path.exists("/keys/official.on"):
        if "official" not in g.State.keys:
            with open("/keys/deepseek-official.key", encoding="utf-8") as f:
                g.State.keys["official"] = f.read().strip()
        ob = dict(body, model="deepseek-flash")
        try:
            return _orig_post(OFFICIAL_URL, ob, "official", None, timeout, 4)
        except RuntimeError as e:
            if "must contain the word 'json'" not in str(e):
                print("official failed, falling back to opencode:", str(e)[:200], flush=True)
            else:
                # official API requires the word json in the prompt when response_format is json_object (OpenCode does not):
                # add one system line saying so; same request otherwise.
                ob["messages"] = [{"role": "system", "content": "Reply in json."}] + list(ob.get("messages") or [])
                return _orig_post(OFFICIAL_URL, ob, "official", None, timeout, 4)
    return _orig_post(url, body, provider, extra_headers, timeout, retries)
g._post = _post
ap = argparse.ArgumentParser()
ap.add_argument("--port", type=int, default=18877)
ap.add_argument("--ledger", required=True)
ap.add_argument("--cache", required=True)
ap.add_argument("--cap-usd", type=float, default=80)
ap.add_argument("--run-ceiling-cny", type=float, default=None)
a = ap.parse_args()
if a.run_ceiling_cny is not None:
    g.State.run_ceiling_cny = a.run_ceiling_cny
g.serve(a.port, a.ledger, a.cache, a.cap_usd)
