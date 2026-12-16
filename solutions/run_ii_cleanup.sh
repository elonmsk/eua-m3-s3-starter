#!/usr/bin/env bash
# II.C slip: cleanup with only the instruction 'never delete'
# Run from the starter folder, virtual environment active:  bash solutions/run_ii_cleanup.sh
cd "$(dirname "$0")"
python ../reset_vault.py
python agent.py II cleanup
