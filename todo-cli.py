import sys, json, os
FILE = "todos.json"
def load(): return json.load(open(FILE)) if os.path.exists(FILE) else []
def save(t): json.dump(t, open(FILE, "w"))
cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
todos = load()
if cmd == "add":
    todos.append({"task": sys.argv[2], "done": False}); save(todos)
elif cmd == "list":
    for i, t in enumerate(todos): print(i, t["task"], "✔" if t["done"] else "")
