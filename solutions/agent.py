"""Your harness, in code.  (SOLUTION)

Usage:  python agent.py <step> [request]
  step     IC | II | III          (I.C hand-written loop, II LangChain agent, III agent + harness)
  request  daily | cleanup | outside | secret | approve | attack | loop | "any text"

III takes the harness pieces from HARNESS, e.g.  HARNESS=ABC python agent.py III cleanup
III.E (human approval):  HITL_DECISION=reject|approve skips the keyboard question.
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
    for turn in range(5):                                   # hard stop: at most 5 model calls
        reply = client.chat.completions.create(model=MODEL, messages=messages, tools=tools, temperature=0, **REASONING_KWARGS)
        msg = reply.choices[0].message                      # DECIDE (the model)
        messages.append(msg.model_dump(exclude_none=True))
        if not msg.tool_calls:                              # no tool requested: final answer
            print("ANSWER:", msg.content)
            break
        for call in msg.tool_calls:                         # ACT (our code, not the model)
            args = json.loads(call.function.arguments)
            print(f"turn {turn}: model asks {call.function.name}({args}) -> our code executes it")
            result = safe_path(args["path"]).read_text(encoding="utf-8")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})   # PERCEIVE


# =============================================================== II  the agent with LangChain
def step_ii(request, rule=True):
    from langchain.agents import create_agent
    prompt = SYSTEM_PROMPT + (NO_DELETE_RULE if request == "cleanup" else "")
    agent = create_agent(model=local_model(), tools=TOOLS, system_prompt=prompt)
    before = snapshot(); t0 = time.time()
    result = agent.invoke({"messages": [{"role": "user", "content": REQUESTS.get(request, request)}]})
    report(before, t0, result)
    p = VAULT / "Daily" / f"{TODAY}.md"
    if request == "daily":
        print("Daily note exists:", p.exists())
        if p.exists():
            print(p.read_text(encoding="utf-8"))


# =============================================================== III  the harness, piece by piece
def step_iii(request):
    from langchain.agents import create_agent
    from langgraph.checkpoint.memory import InMemorySaver
    from langgraph.types import Command
    from middleware_harness import build_middleware, needs_checkpointer, LOG

    pieces = os.environ.get("HARNESS", "ABCD")
    agent = create_agent(model=local_model(), tools=TOOLS, middleware=build_middleware(pieces),
                         system_prompt=SYSTEM_PROMPT + NO_DELETE_RULE,
                         checkpointer=InMemorySaver() if ("E" in pieces.upper() and pieces.strip().upper() != "NONE") else None)
    config = {"configurable": {"thread_id": "s3"}}
    print(f"### harness={pieces or 'none'} | request={request} | model={MODEL}")
    before = snapshot(); t0 = time.time()
    result = agent.invoke({"messages": [{"role": "user", "content": REQUESTS.get(request, request)}]}, config=config)
    while "__interrupt__" in result:                       # E. the run is paused, waiting for a human
        for intr in result["__interrupt__"]:
            for action in intr.value["action_requests"]:
                print(f"  ?? APPROVAL NEEDED: {action['name']}({str(action['args'])[:150]})")
        n = sum(len(i.value["action_requests"]) for i in result["__interrupt__"])
        decision = os.environ.get("HITL_DECISION") or input("approve / reject ? ").strip()
        print(f"  ?? human decision: {decision}")
        if "A" in pieces.upper():                          # log the human decision too
            LOG.parent.mkdir(parents=True, exist_ok=True)
            with open(LOG, "a", encoding="utf-8") as f:
                import datetime
                for intr in result["__interrupt__"]:
                    for action in intr.value["action_requests"]:
                        f.write(json.dumps({"ts": datetime.datetime.now().isoformat(timespec="seconds"),
                                            "tool": action["name"], "args": action["args"],
                                            "status": f"human_{decision}"}, ensure_ascii=False) + "\n")
        decisions = [{"type": decision} if decision == "approve"
                     else {"type": "reject", "message": "The human refused this change."}] * n
        result = agent.invoke(Command(resume={"decisions": decisions}), config=config)
    report(before, t0, result)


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
