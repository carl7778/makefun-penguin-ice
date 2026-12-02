import os

# Sell Ice to a Penguin in One Line
# slug: u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624
# The program writes exactly one line to /output/entry.txt.
# No trailing newline: the file is exactly the 155-character pitch.
# ENTRY_OUTPUT is only a local-test override; the grader uses /output/entry.txt.

LINE = "Your waddle turns heads, your tuxedo never wrinkles — now give your drink the same treatment with ice so clear, your reflection will ask for its autograph."

if not 1 <= len(LINE) <= 199:
    raise SystemExit("line must be 1-199 characters")

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
