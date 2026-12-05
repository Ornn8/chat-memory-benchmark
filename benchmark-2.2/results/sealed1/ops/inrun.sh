#!/bin/bash
# Runs inside a fresh container: clean copies of harness + entry, outputs to /out, entry setup, then launch.
set -e
cp -a /harness_ro /work/harness && cp -a /entry_ro /work/entry
mkdir -p /out/runs/bench22/natural && ln -s /out/runs /work/harness/runs
ln -sf /gwledger/spend-ledger.jsonl /out/runs/bench22/spend-ledger.jsonl; ln -sf /gwledger/spend-ledger.jsonl /out/runs/bench22/natural/spend-ledger.jsonl
cd /work/entry
[ -f /cfg/setup.sh ] && bash /cfg/setup.sh
rc=0; python /ops/launch.py "$@" || rc=$?
if [ "$1" != probe ]; then python /ops/scan_q.py || true; fi
exit $rc
