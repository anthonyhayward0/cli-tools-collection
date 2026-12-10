import sys, hashlib
path = sys.argv[1]
h = hashlib.sha256(open(path, "rb").read()).hexdigest()
print(f"sha256({path}) = {h}")
