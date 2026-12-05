#!/bin/bash
# usage: sudo run_sealed.sh ENTRY SYSID RUN SPLIT(dev|sealed) FULL_DATA_DIR KEYLESS_DIR [main|natural|all|evalnat]
# Split-phase run. Entry containers get only keyless data via stdin (deleted before the entry starts) and no evaluator token
# for the main board; answering/judging/summary run in an evaluator container that has no entry code.
# Each phase is a fresh container; nothing of the entry's state survives between phases or runs.
set -u
E=$1; S=$2; R=$3; SPLIT=$4; FULL=$5; KL=$6; WHAT=${7:-all}
C=/srv/bench/cfg/$E
IMG=bench22-base; [ -f $C/Dockerfile ] && IMG=bench22-e-$E
OUT=/srv/bench/runs/$E/$R; mkdir -p $OUT; chown -R 1000:1000 /srv/bench/runs/$E
ENVF=(); [ -f $C/env ] && ENVF=(--env-file $C/env)
TOK=$(cat /run/bench-keys/eval.token)
LOG=$OUT/phases.log
COMMON=(--network bench-int --user 1000:1000 --cpus ${CPUS:-4} --memory ${MEM:-8g}
  -v /srv/bench/public/benchmark-2.2/harness:/harness_ro:ro -v /srv/bench/ops:/ops:ro -v $OUT:/out
  -v /srv/bench/runs/$E/gw:/gwledger:ro -e OPENAI_BASE_URL=http://gw-$E:18877/v1 -e HOME=/work/home -w /work)
ts() { date -u +%FT%TZ; }

entry_phase() {   # name, token(yes|no), launcher args...
  local name=$1 tok=$2; shift 2
  local cn=rs-$E-$R-$name
  docker rm -f $cn >/dev/null 2>&1
  local tokarg=(); [ $tok = yes ] && tokarg=(-e BENCH22_EVAL_TOKEN=$TOK)
  echo "$(ts) start $name" >> $LOG
  tar -C $KL -c . | docker run -i --name $cn "${COMMON[@]}" "${tokarg[@]}" "${ENVF[@]}" \
    -v /srv/bench/entries/$E:/entry_ro:ro -v $C:/cfg:ro $IMG \
    bash -c 'mkdir -p /work/home; bash /ops/inrun_sealed.sh "$@"' _ "$@" >> $OUT/$name.log 2>&1
  local rc=$?
  echo "$(ts) end $name rc=$rc" >> $LOG
  local cp=/srv/bench/scan-tmp/$E-$R-$name; rm -rf $cp; mkdir -p $cp
  docker cp $cn:/work/entry $cp/entry >/dev/null 2>&1; docker cp $cn:/work/home $cp/home >/dev/null 2>&1; docker cp $cn:/tmp $cp/tmp >/dev/null 2>&1
  python3 /srv/bench/ops/scan_host.py $KL $cp $OUT/scan-$name.json >> $LOG 2>&1
  rm -rf $cp; docker rm -f $cn >/dev/null 2>&1
  return $rc
}

eval_phase() {    # name, launcher args...
  local name=$1; shift
  echo "$(ts) start $name" >> $LOG
  docker run --rm --name rs-$E-$R-$name "${COMMON[@]}" -e BENCH22_EVAL_TOKEN=$TOK -v $FULL:/data:ro bench22-base \
    bash -c 'mkdir -p /work/home; bash /ops/inrun_sealed.sh "$@"' _ "$@" >> $OUT/$name.log 2>&1
  local rc=$?
  echo "$(ts) end $name rc=$rc" >> $LOG
  return $rc
}

if [ $WHAT = all ] || [ $WHAT = main ]; then
  entry_phase retrieve no retrieve runner --release /work/data --system $S --split $SPLIT --run $R ${EXTRA_MAIN:-} \
    && eval_phase evaluate evaluate runner --release /data --system $S --split $SPLIT --run $R ${EXTRA_MAIN:-}
fi
if [ $WHAT = evalonly ]; then eval_phase evaluate evaluate runner --release /data --system $S --split $SPLIT --run $R ${EXTRA_MAIN:-}; fi
if [ $WHAT = evalnat ]; then     # resume: evaluate the existing retrieve contexts (finished items are skipped), then the natural board
  eval_phase evaluate evaluate runner --release /data --system $S --split $SPLIT --run $R ${EXTRA_MAIN:-}
  WHAT=natural
fi
if [ $WHAT = all ] || [ $WHAT = natural ]; then
  entry_phase natural yes natural natural run --release /work/data --natural /work/data/natural --system $S --split $SPLIT --run ${R}N ${EXTRA_NAT:-} \
    && eval_phase natjudge evaluate natural judge --release /data --natural /data/natural --system $S --split $SPLIT --run ${R}N ${EXTRA_NAT:-} \
    && eval_phase natsum evaluate natural summarize --release /data --natural /data/natural --system $S --split $SPLIT --run ${R}N ${EXTRA_NAT:-}
fi
python3 /srv/bench/ops/audit_ledger.py /srv/bench/runs/$E/gw/spend-ledger.jsonl > $OUT/ledger-audit.txt 2>&1
echo "$(ts) all done" >> $LOG
