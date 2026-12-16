"""III  The harness, piece by piece. Each piece is a LangChain middleware.

Complete the pieces marked TODO during the session. The complete version is in solutions/middleware_harness.py.
"""
import datetime, json, os, pathlib

from vault_tools import VAULT

LOG = pathlib.Path(os.environ.get("HARNESS_LOG", VAULT.parent / "logs" / "tool_calls.jsonl"))


# ---------- A. Trace: one JSON line per tool call, in logs/tool_calls.jsonl ----------
# TODO III.A
# from langchain.agents.middleware import wrap_tool_call
#
# @wrap_tool_call
# def trace(request, handler):
#     call = request.tool_call
#     result = handler(request)          # run the tool (or the inner refusals)
#     entry = {...}                      # ts, tool, args, status, result (first 160 chars)
#     append json.dumps(entry) + "\n" to LOG
#     return result


# ---------- helper: a refusal is a tool result the model reads, not a crash ----------
# TODO III.B
# from langchain.messages import ToolMessage
#
# def refuse(request, reason):
#     return ToolMessage(content=f"REFUSED by harness: {reason}",
#                        tool_call_id=request.tool_call["id"], status="error")


# ---------- B. Block: delete_note is never executed ----------
# TODO III.B  a wrap_tool_call that refuses every delete_note call


# ---------- C. Bound: writes only inside Daily/ (+ a limit on model calls) ----------
# TODO III.C  a wrap_tool_call that refuses write_note outside Daily/ (and paths containing "..")
# TODO III.C  from langchain.agents.middleware import ModelCallLimitMiddleware
#             call_limit = ModelCallLimitMiddleware(run_limit=8, exit_behavior="end")


# ---------- D. Protect: mask API keys in tool results before they reach the model ----------
# TODO III.D  from langchain.agents.middleware import PIIMiddleware
#             mask_keys = PIIMiddleware("api_key", detector=r"sk-[A-Za-z0-9-]{10,}", strategy="redact",
#                                      apply_to_input=False, apply_to_tool_results=True)


# ---------- E. Approve: a human validates before an EXISTING note is modified ----------
# TODO III.E  from langchain.agents.middleware import HumanInTheLoopMiddleware
#             approve = HumanInTheLoopMiddleware(interrupt_on={"write_note": {... "when": note_exists}})


def build_middleware(pieces: str):
    """Return the middleware list for the pieces asked, e.g. 'ABC'. Order matters: A first (outermost)."""
    pieces = pieces.upper()
    if pieces.strip() == "NONE":
        pieces = ""
    middleware = []
    # TODO: append each piece that is in `pieces` (A, B, C, D, E), in this order.
    return middleware


def needs_checkpointer(pieces: str) -> bool:
    return "E" in pieces.upper()
