"""Copy the prepared make.fun entry image to the grader output directory."""
from pathlib import Path
import os
import shutil
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "entry.png"
OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DESTINATION = OUTPUT / "entry.png"

OUTPUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SOURCE, DESTINATION)

# Match the image gate's size limits and report any issue on stderr.
data = SOURCE.read_bytes()
problems = []
if len(data) > 1_048_576:
    problems.append(f"picture cap: entry.png is {len(data)} bytes (max 1048576)")
if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
    problems.append("picture: entry.png is not a readable PNG")
else:
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        problems.append(f"picture cap: entry.png is {width}x{height} pixels (expected 1024x1024)")
if problems:
    print(f"main.py: copied entry.png, but the gate refuses it ({len(problems)} reason{'s' if len(problems) != 1 else ''}):", file=sys.stderr)
    for problem in problems:
        print(f"  {problem}", file=sys.stderr)
