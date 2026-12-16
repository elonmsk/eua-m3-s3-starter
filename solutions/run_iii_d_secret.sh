#!/usr/bin/env bash
# III.D mask the fake API key: without D, then with D
# Run from the starter folder, virtual environment active:  bash solutions/run_iii_d_secret.sh
cd "$(dirname "$0")"
python ../reset_vault.py
HARNESS=A python agent.py III secret
HARNESS=ABCD python agent.py III secret
