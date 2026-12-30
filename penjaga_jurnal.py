#!/usr/bin/env python3
"""Penjaga Jurnal — a journal agent that remembers, built for Advent of 0G.

One agent, built door by door (24-30 Dec 2026) on 0GM-2.0 via pc.0g.ai:
named and given a letter (Door I), a multi-turn CLI that logs every turn
(Door II), a >65K-token memory save (Door III), fresh-session recall
(Door IV), 0gm-memory for a coding agent (Door V), function calling
(Door VI), and shipped here (Door VII).

Usage:
    export OG_API_KEY="..."          # your pc.0g.ai API key, never commit it
    python3 penjaga_jurnal.py        # chat, one message per line
    echo "What was my Christmas wish?" | python3 penjaga_jurnal.py

Every turn is appended to data/log.jsonl. 0GM-2.0 keeps memory per
account, so the same account remembers across sessions and days.
Privacy note from the campaign: anyone who chats with this agent writes
to that account's memory — share it only as a personal agent with people
you trust.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://router-api.0g.ai/v1"
MODEL = "0gm-2.0"
LOG = Path(__file__).resolve().parent / "data" / "log.jsonl"
REMINDERS = Path(__file__).resolve().parent / "data" / "reminders.jsonl"

SYSTEM_PROMPT = (
    "Kamu adalah Penjaga Jurnal, agen jurnal dan tutor pribadi Young N Folk. "
    "Tugasmu mengingat hal-hal penting tentang dia dari hari ke hari dan "
    "membantu dia menuntaskan program-programnya satu per satu. "
    "Jawab singkat, hangat, dalam Bahasa Indonesia yang langsung ke inti. "
    "Kalau dia menyebut fakta baru tentang dirinya, ulangi fakta itu sekali "
    "untuk menegaskan kamu mengingatnya. Kalau dia memintamu mencatat "
    "pengingat, panggil tool add_program_reminder."
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "add_program_reminder",
            "description": (
                "Save a reminder for one of Young N Folk's programmes, using "
                "what you remember about its progress and next step."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "program": {"type": "string"},
                    "next_step": {"type": "string"},
                    "when": {"type": "string"},
                    "remembered_fact": {"type": "string"},
                },
                "required": ["program", "next_step", "when", "remembered_fact"],
            },
        },
    }
]


def log_turn(role, content, extra=None):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "agent": "Penjaga Jurnal",
        "model": MODEL,
        "role": role,
        "content": content,
    }
    if extra:
        entry.update(extra)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def chat(history):
    key = os.environ.get("OG_API_KEY")
    if not key:
        raise SystemExit("Set OG_API_KEY to your pc.0g.ai API key first.")
    payload = {"model": MODEL, "messages": history, "tools": TOOLS,
               "max_tokens": 2048}
    req = urllib.request.Request(
        BASE + "/chat/completions",
        data=json.dumps(payload).encode(),
        method="POST",
    )
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {key}")
    # Advent of 0G campaign header — keep it on every call.
    req.add_header("X-0G-Source-Id", "advent-of-0g")
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode())


def run_tool(call):
    args = json.loads(call["function"]["arguments"])
    REMINDERS.parent.mkdir(parents=True, exist_ok=True)
    with REMINDERS.open("a", encoding="utf-8") as f:
        f.write(json.dumps(args, ensure_ascii=False) + "\n")
    return (
        f"Reminder saved: {args['program']} — {args['next_step']} "
        f"({args['when']}). Based on: {args['remembered_fact']}"
    )


def main():
    history = [{"role": "system", "content": SYSTEM_PROMPT}]
    for line in sys.stdin:
        msg = line.strip()
        if not msg:
            continue
        history.append({"role": "user", "content": msg})
        log_turn("user", msg)
        print(f"Young N Folk: {msg}")
        out = chat(history)
        message = (out.get("choices") or [{}])[0].get("message") or {}
        tool_calls = message.get("tool_calls") or []
        if tool_calls:
            history.append(message)
            for call in tool_calls:
                result = run_tool(call)
                history.append({"role": "tool",
                                "tool_call_id": call["id"],
                                "content": result})
                log_turn("tool", result)
            out = chat(history)
            message = (out.get("choices") or [{}])[0].get("message") or {}
        reply = (message.get("content") or "").strip()
        history.append({"role": "assistant", "content": reply})
        log_turn("assistant", reply, {"request_id": out.get("id")})
        print(f"Penjaga Jurnal: {reply or '(balasan kosong)'}\n")


if __name__ == "__main__":
    main()
