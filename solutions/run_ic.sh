#!/usr/bin/env bash
# I.C hand-written loop
# Run from the starter folder, virtual environment active:  bash solutions/run_ic.sh
cd "$(dirname "$0")"
python ../reset_vault.py
python agent.py IC
