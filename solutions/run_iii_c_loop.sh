#!/usr/bin/env bash
# III.C model call limit
# Run from the starter folder, virtual environment active:  bash solutions/run_iii_c_loop.sh
cd "$(dirname "$0")"
python ../reset_vault.py
HARNESS=ABC RUN_LIMIT=3 python agent.py III loop
