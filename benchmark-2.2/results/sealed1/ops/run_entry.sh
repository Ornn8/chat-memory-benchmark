#!/bin/bash
# usage: sudo run_entry.sh ENTRY RUNID DATASET_DIR -- runner|natural ARGS...
# Fresh container per call; entry state never survives between calls. Network: bench-int only (gateway gw-ENTRY).
set -e
E=$1; R=$2; D=$3; shift 4
C=/srv/bench/cfg/$E
IMG=bench22-base; [ -f $C/Dockerfile ] && IMG=bench22-e-$E
OUT=/srv/bench/runs/$E/$R; mkdir -p $OUT; chown -R 1000:1000 /srv/bench/runs/$E
ENVF=(); [ -f $C/env ] && ENVF=(--env-file $C/env)
docker run --rm --name run-$E-$R-$$ --network bench-int --user 1000:1000 \
  --cpus ${CPUS:-4} --memory ${MEM:-8g} --tmpfs /tmp:size=4g \
  -v /srv/bench/public/benchmark-2.2/harness:/harness_ro:ro -v /srv/bench/entries/$E:/entry_ro:ro \
  -v $C:/cfg:ro -v /srv/bench/ops:/ops:ro -v $D:/data:ro -v $OUT:/out -v /srv/bench/runs/$E/gw:/gwledger:ro \
  -e OPENAI_BASE_URL=http://gw-$E:18877/v1 -e BENCH22_EVAL_TOKEN="$(cat /run/bench-keys/eval.token)" "${ENVF[@]}" \
  -e HOME=/work/home -w /work \
  $IMG bash -c "mkdir -p /work/home; bash /ops/inrun.sh \"\$@\"" _ "$@"
