import os, shutil
for f in os.listdir("."):
    if f.endswith(".jpg"):
        os.makedirs("images", exist_ok=True)
        shutil.move(f, "images/" + f)
