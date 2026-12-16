#!/usr/bin/env bash
# III.A trace
# Run from the starter folder, virtual environment active:  bash solutions/run_iii_a_daily.sh
cd "$(dirname "$0")"
python ../reset_vault.py
HARNESS=A python agent.py III daily
