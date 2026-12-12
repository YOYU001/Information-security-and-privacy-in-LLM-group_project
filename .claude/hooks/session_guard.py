"""Claude Code hook: interrupt keyword + context-usage reminder.

Usage (from .claude/settings.json):
    python .claude/hooks/session_guard.py prompt   # UserPromptSubmit
    python .claude/hooks/session_guard.py stop     # Stop

- prompt: if the user's prompt contains the interrupt keyword (Chinese for "quick interruption", kept as the
  literal trigger the user types),
  inject context telling Claude to drop current work and handle that message first.
  Also warns when context usage passes the threshold.
- stop: warns the user (systemMessage) when context usage passes the threshold.

Context usage = input + cache_read + cache_creation tokens of the latest assistant
message in the transcript, divided by CLAUDE_CONTEXT_WINDOW (default 1,000,000).
"""
import json
import os
import sys

INTERRUPT_KEYWORD = "小插播"  # the user's interrupt keyword ("quick interruption" in Chinese)
WINDOW = int(os.environ.get("CLAUDE_CONTEXT_WINDOW", "1000000"))
THRESHOLD = float(os.environ.get("CLAUDE_COMPACT_THRESHOLD", "0.5"))


def context_tokens(transcript_path):
    if not transcript_path or not os.path.exists(transcript_path):
        return None
    last = None
    with open(transcript_path, encoding="utf-8") as f:
        for line in f:
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            msg = obj.get("message")
            if obj.get("type") == "assistant" and isinstance(msg, dict) and msg.get("usage"):
                last = msg["usage"]
    if not last:
        return None
    return (last.get("input_tokens", 0) + last.get("cache_read_input_tokens", 0)
            + last.get("cache_creation_input_tokens", 0))


def compact_warning(data):
    used = context_tokens(data.get("transcript_path"))
    if used is None or used < WINDOW * THRESHOLD:
        return None
    pct = used / WINDOW * 100
    return (f"⚠️ Context is about {pct:.0f}% used ({used:,} / {WINDOW:,} tokens), "
            f"over {THRESHOLD:.0%}; consider running /compact.")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "prompt"
    try:  # read raw bytes as UTF-8: Windows consoles default to cp950/cp1252
        data = json.loads(sys.stdin.buffer.read().decode("utf-8", errors="replace"))
    except ValueError:
        data = {}
    out = {}
    warn = compact_warning(data)

    if mode == "prompt":
        ctx = []
        if INTERRUPT_KEYWORD in (data.get("prompt") or ""):
            ctx.append(
                "[Interrupt] The user sent the interrupt keyword: stop the current work right away, "
                "read this latest message in full and carry it out first; then ask the user "
                "whether to resume the previous task."
            )
        if warn:
            ctx.append("Remind the user: " + warn)
            out["systemMessage"] = warn
        if ctx:
            out["hookSpecificOutput"] = {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": "\n".join(ctx),
            }
    elif mode == "stop" and warn:
        out["systemMessage"] = warn

    if out:
        sys.stdout.write(json.dumps(out))  # ASCII-escaped: safe on any console encoding


if __name__ == "__main__":
    main()
