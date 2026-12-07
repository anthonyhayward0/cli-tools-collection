import sys, hashlib, os
seen = {}
for f in os.listdir(sys.argv[1]):
    h = hashlib.md5(open(os.path.join(sys.argv[1], f), "rb").read()).hexdigest()
    seen.setdefault(h, []).append(f)
for h, files in seen.items():
    if len(files) > 1: print("Duplicate:", files)
