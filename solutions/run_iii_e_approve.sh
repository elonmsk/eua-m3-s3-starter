#!/usr/bin/env bash
# III.E human approval (asks approve / reject; or set HITL_DECISION=reject|approve). Separate demo: no F.
# Run from the starter folder, virtual environment active:  bash solutions/run_iii_e_approve.sh
cd "$(dirname "$0")"
python ../reset_vault.py
printf '# 2026-12-16\n\n- Morning: read [[Courses/AI-Agents]].\n' > ../vault/Daily/2026-12-16.md
HARNESS=ABCDE python agent.py III approve
