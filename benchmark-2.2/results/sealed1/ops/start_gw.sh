#!/bin/bash
# usage: start_gw.sh NAME [LOCAL_URL]   -> container gw-NAME on bench-int (+ egress bridge), ledger/cache in /srv/bench/runs/NAME
set -e
N=$1; L=${2:-}
mkdir -p /srv/bench/runs/$N/gw; chown -R 1000:1000 /srv/bench/runs/$N
docker rm -f gw-$N >/dev/null 2>&1 || true
docker run -d --name gw-$N --network bench-int --user 1000:1000 \
  -v /srv/bench/public/benchmark-2.2/harness:/harness:ro -v /srv/bench/ops:/ops:ro -v /srv/bench/runs/$N/gw:/out \
  -v /run/bench-keys:/keys:ro --env-file /run/bench-keys/dash.env \
  -e BENCH22_DEEPSEEK_KEY_FILE=/keys/deepseek.key -e BENCH22_EVAL_TOKEN="$(cat /run/bench-keys/eval.token)" \
  -e BENCH22_LOCAL_URL="$L" -e BENCH22_DEEPSEEK_CONCURRENCY=${DSC:-4} -e BENCH22_DASH_CONCURRENCY=${DAC:-6} \
  bench22-base python /ops/gw_main.py --ledger /out/spend-ledger.jsonl --cache /out/gateway-cache.sqlite3 ${CEIL:+--run-ceiling-cny $CEIL} >/dev/null
docker network connect bridge gw-$N
echo gw-$N up
