import os

TEXT = "GHOSTWRITER: haunt a novelist's typewriter and rewrite her sentences nightly, steering her story toward the ending you died trying to reach."
assert 1 <= len(TEXT) <= 140, len(TEXT)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
