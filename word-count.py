import sys
path = sys.argv[1]
with open(path) as f:
    text = f.read()
print("Words:", len(text.split()))
