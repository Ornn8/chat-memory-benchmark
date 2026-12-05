#!/bin/bash
# usage: drive_bench.sh NAME SYSID [steps]   (steps: main sent nat judge ; default all)
N=$1; S=$2; STEPS=${3:-"main sent nat judge"}
L=/srv/bench/runs/$N/logs; mkdir -p $L
RE=/srv/bench/ops/run_entry.sh; D=/srv/bench/public/benchmark-2.2/dataset
step() { # name runid args...
  local nm=$1 rid=$2; shift 2
  local t0=$(date +%s)
  echo "[$(date -u +%FT%TZ)] START $nm" >> $L/steps.log
  sudo $RE $N $rid $D -- "$@" > $L/$rid-$nm.log 2>&1
  local rc=$?
  echo "[$(date -u +%FT%TZ)] END $nm rc=$rc secs=$(( $(date +%s)-t0 ))" >> $L/steps.log
}
for s in $STEPS; do
  case $s in
    main)  step main  chk-main runner --release /data --system $S --split dev --run chk-main --sample 20;;
    sent)  step sent  chk-sent runner --release /data --system $S --split dev --run chk-sent --sentinel;;
    nat)   step nat   chk-nat  natural run --release /data --natural /data/natural --system $S --split dev --run chk-nat --sample 8;;
    judge) step judge chk-nat  natural judge --release /data --natural /data/natural --system $S --split dev --run chk-nat --sample 8;;
  esac
done
echo "[$(date -u +%FT%TZ)] ALL DONE" >> $L/steps.log
