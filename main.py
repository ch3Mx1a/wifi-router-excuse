import os

line = "Sorry, I was feeling a little LAN-ly and needed some space."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
