#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan for making $1,000 in the first week with an AI
agent to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python standard library only; no network access.
"""

import os

TEXT = (
    "Sell a missed-call text-back service to local businesses; your AI agent "
    "does the work. The agent finds 40 clinics, salons and plumbers missing "
    "calls after hours, then offers each a $250 setup: every missed call gets "
    "an instant text back to book. Days 1-2 the agent sends 40 outreach "
    "messages; days 3-4 it demos for each reply and books a call. "
    "Days 5-7: close 4 clients at $250 each and send payment links; the agent "
    "sets up each account on a free tier, so starting costs $0. Expect 40 "
    "messages to bring 10 replies, 4 sales. Card fees run about 3% ($30), so "
    "offer bank transfer too; even all-card you land $970, plus a $50 monthly "
    "plan on day 7, passing $1,000. Start today: tell your agent to list 40 "
    "local businesses missing calls after hours."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
