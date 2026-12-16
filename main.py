#!/usr/bin/env python3
"""Writes the contest entry to output/entry.txt (<=1000 characters)."""
import os

ENTRY = """THE 4-LINE COLD EMAIL — any B2B sales team can send this

Subject lines (pick one):
1. {{firstName}}, quick idea for {{company}}'s {{painArea}}
2. Saw {{trigger}} — worth a 12-min look?
3. How {{peerCompany}} cut {{metric}} by {{result}}

Line 1 — Trigger opener (personalize in 20 seconds):
"Noticed {{trigger: new hire / funding / new location / tech change}} at {{company}} — teams usually feel {{pain}} right after that."

Line 2 — Pain mirror:
"Most {{role}}s tell us {{pain}} eats about {{hours}} a week once {{trigger}} hits."

Line 3 — One proof:
"{{peerCompany}} fixed it with {{product}}: {{metric}} improved {{result}} in {{timeframe}}."

Line 4 — Soft CTA:
"Open to a 12-min look at how they'd set it up for {{company}}? If it's not useful, I'll close the loop."

Rules: one trigger, one proof, one ask. No attachments, no calendar link in email #1. Send Tue–Thu, 8–10 a.m. prospect time."""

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
