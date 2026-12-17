import os
import sys

LINE = "Two broken spokes and you still called me 'a bit bent'; I'm not 'a bit' anything, I'm structurally compromised."

content = LINE + "\n"

if not (1 <= len(content) <= 280 and content.strip()):
    raise ValueError("content validation failed")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

primary_path = os.sep.join([output_dir, "entry.txt"])
with open(primary_path, "w", encoding="utf-8") as f:
    f.write(content)

if output_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(content)
    except Exception:
        pass

print(f"{primary_path} {len(content)}")
