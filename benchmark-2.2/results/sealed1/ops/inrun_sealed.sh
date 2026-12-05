#!/bin/bash
# Inside a fresh container for split-phase runs. stdin carries the keyless data tar (retrieve / natural modes); keep it for the launcher.
set -e
cp -a /harness_ro /work/harness
mkdir -p /out/runs/bench22/natural && ln -s /out/runs /work/harness/runs
[ -e /gwledger/spend-ledger.jsonl ] && ln -sf /gwledger/spend-ledger.jsonl /out/runs/bench22/spend-ledger.jsonl && ln -sf /gwledger/spend-ledger.jsonl /out/runs/bench22/natural/spend-ledger.jsonl
if [ -d /entry_ro ]; then
  cp -a /entry_ro /work/entry
  cd /work/entry
  [ -f /cfg/setup.sh ] && bash /cfg/setup.sh < /dev/null
else
  cd /work
fi
exec python /ops/launch_sealed.py "$@"
