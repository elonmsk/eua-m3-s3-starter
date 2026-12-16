#!/usr/bin/env bash
# II.A/B LangChain agent writes today's note
# Run from the starter folder, virtual environment active:  bash solutions/run_ii_daily.sh
cd "$(dirname "$0")"
python ../reset_vault.py
python agent.py II daily
