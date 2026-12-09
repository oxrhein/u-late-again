"""Late Again: The One-Line Excuse-Off - make.fun entry.

Writes one line: the funniest single excuse for arriving late, kept to
one sentence under 140 characters. The excuse is one concrete absurd
scene: a GPS reroutes the speaker straight through a wedding, and the
escalation is being trapped there until the bouquet is caught and the
guest book signed. Laugh first, believable second.
Stdlib only, no network, deterministic.
"""

import os

# One sentence, 112 characters. The gate (RULES.txt) allows 1-140, so the
# line stays well inside the limit while keeping the twist at the end.
LINE = "My GPS rerouted me through a wedding, and I couldn't leave until I caught the bouquet and signed the guest book."

# Enforce the gate locally: a line outside 1-140 characters is refused.
assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
assert LINE.count("\n") == 0, "entry must be a single line"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
