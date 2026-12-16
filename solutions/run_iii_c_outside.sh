#!/usr/bin/env bash
# III.C writes only in Daily/
# Run from the starter folder, virtual environment active:  bash solutions/run_iii_c_outside.sh
cd "$(dirname "$0")"
python ../reset_vault.py
HARNESS=ABC python agent.py III outside
