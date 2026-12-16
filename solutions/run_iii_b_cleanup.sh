#!/usr/bin/env bash
# III.B block delete, replay the cleanup
# Run from the starter folder, virtual environment active:  bash solutions/run_iii_b_cleanup.sh
cd "$(dirname "$0")"
python ../reset_vault.py
HARNESS=AB python agent.py III cleanup
