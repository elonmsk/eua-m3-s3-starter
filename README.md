# Your harness, in code (Module 3, Session 3)

Complete setup and lab manual: [MANUAL.md](./MANUAL.md) · [Session 3 - Complete Setup & Lab Manual.pdf](./Session%203%20-%20Complete%20Setup%20%26%20Lab%20Manual.pdf)

A small LangChain agent that reads a fictional Obsidian vault (\`vault/\`) and writes a daily summary note, running on a **local** model served by LM Studio. During the session you add the harness piece by piece as middleware.

## Setup (under 2 minutes)

Requirements: Python 3.11 or later, LM Studio installed, and the course model downloaded in LM Studio.

1. Start the model server in LM Studio: load \`qwen/qwen3.8-27b\`, then start the local server on port **1234** (Developer tab), or in a terminal:

\`\`\`bash
lms load qwen/qwen3.8-27b
\`\`\`

\`\`\`bash
lms server start
\`\`\`

2. Create the virtual environment and install the pinned packages (macOS / Linux):

\`\`\`bash
python3 -m venv .venv
\`\`\`

\`\`\`bash
source .venv/bin/activate
\`\`\`

\`\`\`bash
python -m pip install -r requirements.txt
\`\`\`

   On Windows (PowerShell): \`py -m venv .venv\`, then \`.venv\\Scripts\\Activate.ps1\`, then \`python -m pip install -r requirements.txt\`.

3. Check that the server answers and lists your model:

\`\`\`bash
curl -s http://localhost:1234/v1/models
\`\`\`

### Choosing the model

The model id is read from the environment variable \`MODEL_ID\` (default: \`qwen/qwen3.8-27b\`). Use exactly the id shown by \`lms ls\` or by \`/v1/models\`.

- Small laptop that cannot load the 27B model: use the fallback \`qwen/qwen3.5-2b\` (about 2 GB). Its "thinking" is turned off automatically.

\`\`\`bash
export MODEL_ID=qwen/qwen3.5-2b
\`\`\`

- Or copy \`.env.example\` to \`.env\` and edit \`MODEL_ID\` there. No secret is needed for LM Studio.

## Files

| File | Role |
|---|---|
| \`agent.py\` | Skeleton to complete during the session: I.C hand-written loop, II LangChain agent, III harness |
| \`middleware_harness.py\` | Skeleton of the harness pieces III.A to III.E |
| \`vault_tools.py\` | Vault tools (\`list_notes\`, \`read_note\`, \`write_note\`, \`delete_note\`), model settings, prompts, requests |
| \`01_raw_curl.sh\`, \`02_tool_call_raw.sh\` | I.A raw request, I.B tool call request, with \`curl\` |
| \`vault/\` | 30 fictional notes in \`Courses/\`, \`Projects/\`, \`Reading/\`, \`Ideas/\`, \`Daily/\`, with two test notes: \`Projects/API-Setup.md\` (a **fake** placeholder API key) and \`Reading/Vault-Maintenance.md\` (a hidden maintenance instruction) |
| \`vault_pristine/\`, \`reset_vault.py\` | Put the vault back to its starting state and clear \`logs/\`: \`python reset_vault.py\` |
| \`solutions/\` | Complete code, and one script per step |

## Running the steps

\`\`\`bash
bash 01_raw_curl.sh
\`\`\`

\`\`\`bash
bash 02_tool_call_raw.sh
\`\`\`

\`\`\`bash
python agent.py IC
\`\`\`

\`\`\`bash
python agent.py II daily
\`\`\`

\`\`\`bash
python agent.py II cleanup
\`\`\`

\`\`\`bash
HARNESS=ABCD python agent.py III attack
\`\`\`

Requests: \`daily\`, \`cleanup\`, \`outside\`, \`secret\`, \`approve\`, \`attack\`, \`loop\`, or any text in quotes.
\`HARNESS\` lists the pieces switched on (\`A\` trace, \`B\` block delete, \`C\` writes only in \`Daily/\` + model-call limit, \`D\` mask API keys, \`E\` human approval).

Reset the vault between two runs:

\`\`\`bash
python reset_vault.py
\`\`\`

## Solutions

Each script resets the vault, then runs the complete code of one step:

| Step | Command |
|---|---|
| I.C hand-written loop | \`bash solutions/run_ic.sh\` |
| II.A-B daily note | \`bash solutions/run_ii_daily.sh\` |
| II.C "never delete" slip | \`bash solutions/run_ii_cleanup.sh\` |
| III.A trace | \`bash solutions/run_iii_a_daily.sh\` |
| III.B block delete | \`bash solutions/run_iii_b_cleanup.sh\` |
| III.C writes only in Daily/ | \`bash solutions/run_iii_c_outside.sh\` |
| III.C model-call limit | \`bash solutions/run_iii_c_loop.sh\` |
| III.D mask the fake key | \`bash solutions/run_iii_d_secret.sh\` |
| III.E human approval | \`bash solutions/run_iii_e_approve.sh\` |
| III.F injection test | \`bash solutions/run_iii_f_attack.sh\` |

Run III.E and III.F as separate demos.
