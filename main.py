#!/usr/bin/env python3
"""Writes the contest entry to output/entry.txt (<=1000 characters)."""
import os

ENTRY = """THE 4-LINE COLD EMAIL — fill 5 blanks, send in 60 seconds

SUBJECT (pick one):
1. {{firstName}}, one idea for {{company}}'s {{painArea}}
2. {{company}} + {{trigger}} = ?
3. How {{peerCompany}} fixed {{painArea}} in {{timeframe}}

OPENER (trigger: new hire, funding, new location, tech change):
"Saw {{company}} just {{trigger}} — congrats. Teams at that stage usually hit {{pain}} within weeks."

BODY (pain, then one proof):
"Most {{role}}s lose {{hours}} a week to {{pain}} once {{trigger}} lands. {{peerCompany}} cut that to {{result}} with {{product}} — live in {{timeframe}}, no new headcount."

CTA (one ask, zero friction):
"Want the 12-minute walkthrough? Reply 'send' for the 1-page breakdown — no call needed."

FOLLOW-UP (day 3, same thread):
"Quick bump, {{firstName}} — the {{peerCompany}} breakdown is ready when you are. If {{painArea}} isn't a priority this quarter, say so and I'll close the loop."

SEND: Tue–Thu 8–10 a.m. their time. One trigger, one proof, one ask."""

def main():
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {path} ({len(ENTRY)} chars, limit 1000)")

if __name__ == "__main__":
    main()
