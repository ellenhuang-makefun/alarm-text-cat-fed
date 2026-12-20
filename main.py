import os
parts = []
parts.append("Fifth snooze. ")
parts.append("I have rung five times; ")
parts.append("the cat rang once ")
parts.append("and got fed.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
