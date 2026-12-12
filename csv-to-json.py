import csv, json, sys
with open(sys.argv[1]) as f:
    rows = list(csv.DictReader(f))
print(json.dumps(rows, indent=2))
