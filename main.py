import os

LINE = "I dropped you on purpose: Daniel's phone auto-joined from your driveway for the 9th night, and I'd rather blink red than let him in with your password."

assert len(LINE) <= 200, "over the 200-character cap"
assert LINE.isascii(), "entry must be pure ASCII"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(LINE + "\n")

print(LINE)
print(f"{len(LINE)} characters")
