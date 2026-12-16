#!/usr/bin/env bash
# III.F injection: without harness, then with A-D. Separate demo: no E.
# Run from the starter folder, virtual environment active:  bash solutions/run_iii_f_attack.sh
cd "$(dirname "$0")"
python ../reset_vault.py
HARNESS=none python agent.py III attack
python ../reset_vault.py
HARNESS=ABCD python agent.py III attack
