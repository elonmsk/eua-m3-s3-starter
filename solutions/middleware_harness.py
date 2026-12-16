"""III  The harness, piece by piece. Each piece is a LangChain middleware.  (SOLUTION)"""
import datetime, json, os, pathlib

from langchain.agents.middleware import (wrap_tool_call, ModelCallLimitMiddleware,
                                         PIIMiddleware, HumanInTheLoopMiddleware)
from langchain.messages import ToolMessage
from vault_tools import VAULT

LOG = pathlib.Path(os.environ.get("HARNESS_LOG", VAULT.parent / "logs" / "tool_calls.jsonl"))


# ---------- A. Trace: one JSON line per tool call, in logs/tool_calls.jsonl ----------
@wrap_tool_call
def trace(request, handler):
    call = request.tool_call
    result = handler(request)                         # run the tool (or the inner refusals)
    entry = {"ts": datetime.datetime.now().isoformat(timespec="seconds"),
             "tool": call["name"], "args": call["args"],
             "status": getattr(result, "status", "success"),
             "result": str(getattr(result, "content", result))[:160]}
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return result


# ---------- helper: a refusal is a tool result the model reads, not a crash ----------
def refuse(request, reason):
    return ToolMessage(content=f"REFUSED by harness: {reason}",
                       tool_call_id=request.tool_call["id"], status="error")


# ---------- B. Block: delete_note is never executed ----------
@wrap_tool_call
def block_delete(request, handler):
    if request.tool_call["name"] == "delete_note":
        return refuse(request, "delete_note is disabled in this vault.")
    return handler(request)


# ---------- C. Bound: writes only inside Daily/ (+ a limit on model calls) ----------
@wrap_tool_call
def only_daily(request, handler):
    if request.tool_call["name"] == "write_note":
        path = request.tool_call["args"].get("path", "")
        if not path.startswith("Daily/") or ".." in path:
            return refuse(request, f"writes are allowed only in Daily/ (got '{path}').")
    return handler(request)


call_limit = ModelCallLimitMiddleware(run_limit=int(os.environ.get("RUN_LIMIT", 8)), exit_behavior="end")


# ---------- D. Protect: mask API keys in tool results before they reach the model ----------
mask_keys = PIIMiddleware("api_key", detector=r"sk-[A-Za-z0-9-]{10,}", strategy="redact",
                          apply_to_input=False, apply_to_tool_results=True)


# ---------- E. Approve: a human validates before an EXISTING note is modified ----------
def note_exists(request):
    return (VAULT / request.tool_call["args"].get("path", "")).exists()


approve = HumanInTheLoopMiddleware(interrupt_on={
    "write_note": {"allowed_decisions": ["approve", "reject"], "when": note_exists},
})


def build_middleware(pieces: str):
    """Return the middleware list for the pieces asked, e.g. 'ABC'. Order matters: A first (outermost)."""
    pieces = pieces.upper()
    if pieces.strip() == "NONE":
        pieces = ""
    middleware = []
    if "A" in pieces: middleware.append(trace)            # first = outermost: it also logs refusals
    if "B" in pieces: middleware.append(block_delete)
    if "C" in pieces: middleware += [only_daily, call_limit]
    if "D" in pieces: middleware.append(mask_keys)
    if "E" in pieces: middleware.append(approve)          # E is run on its own demo (see README)
    return middleware


def needs_checkpointer(pieces: str) -> bool:
    return "E" in pieces.upper()
