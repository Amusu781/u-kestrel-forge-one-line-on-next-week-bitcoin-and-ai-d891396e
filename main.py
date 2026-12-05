import os

ENTRY = "By Friday Bitcoin hits $58,400, my agent flips it four times, and the only trade it loses is the one I make myself."

OUT = os.environ.get("MAKEFUN_OUT", "/output")

os.makedirs(OUT, exist_ok=True)
for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path):
        for root, dirs, files in os.walk(path, topdown=False):
            for f in files:
                os.remove(os.path.join(root, f))
            for d in dirs:
                os.rmdir(os.path.join(root, d))
        os.rmdir(path)
    else:
        os.remove(path)

assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip(), "entry must not be only whitespace"

with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
