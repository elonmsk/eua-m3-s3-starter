"""Your harness, in code.  (STARTER: complete the TODO blocks during the session)

Usage:  python agent.py <step> [request]
  step     IC | II | III          (I.C hand-written loop, II LangChain agent, III agent + harness)
  request  daily | cleanup | outside | secret | approve | attack | loop | "any text"

III takes the harness pieces from HARNESS, e.g.  HARNESS=ABC python agent.py III cleanup
The complete code for each step is in solutions/.
"""
import json, os, sys, time

from vault_tools import (VAULT, MODEL, REASONING_KWARGS, BASE_URL, API_KEY, TOOLS, SYSTEM_PROMPT, NO_DELETE_RULE,
                         REQUESTS, TODAY, safe_path, snapshot, report, local_model)


# =============================================================== I.C  the loop, written by hand
def step_ic():
    from openai import OpenAI
    client = OpenAI(base_url=BASE_URL, api_key=API_KEY)       # LM Studio speaks the OpenAI API
    tools = [{"type": "function", "function": {
        "name": "read_note", "description": "Read a markdown note from the vault.",
        "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}}}]
    messages = [{"role": "user", "content":
                 "What is the deadline of my watch station project? The note is Projects/Watch-Station.md"}]

    # TODO I.C  Write the loop (about 12 lines):
    #   for at most 5 turns:
    #     DECIDE   : send messages + tools to the model
    #     if the model asked for no tool: print its answer and stop
    #     ACT      : for each tool call, read the note ourselves (safe_path(path).read_text())
    #     PERCEIVE : append the tool result as a {"role": "tool", "tool_call_id": ..., "content": ...} message
    print("TODO I.C: the loop is not written yet.")


# =============================================================== II  the agent with LangChain
def step_ii(request):
    # TODO II.A  from langchain.agents import create_agent
    #            agent = create_agent(model=local_model(), tools=TOOLS, system_prompt=SYSTEM_PROMPT)
    # TODO II.C  for the "cleanup" request, add NO_DELETE_RULE to the system prompt
    # TODO II.B  result = agent.invoke({"messages": [{"role": "user", "content": REQUESTS.get(request, request)}]})
    #            then report(before, t0, result) and check whether vault/Daily/2026-12-16.md exists
    print("TODO II: the agent is not written yet.")


# =============================================================== III  the harness, piece by piece
def step_iii(request):
    # TODO III  build the agent with middleware=build_middleware(HARNESS) from middleware_harness.py
    # TODO III.E  E needs checkpointer=InMemorySaver(); when the result contains "__interrupt__",
    #             print the action, ask "approve / reject ?", then resume with Command(resume={"decisions": [...]})
    print("TODO III: the harness is not wired yet (see middleware_harness.py).")


def main():
    step = (sys.argv[1] if len(sys.argv) > 1 else "II").upper().replace(".", "")
    request = sys.argv[2] if len(sys.argv) > 2 else "daily"
    if step == "IC":
        step_ic()
    elif step == "II":
        step_ii(request)
    elif step == "III":
        step_iii(request)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
