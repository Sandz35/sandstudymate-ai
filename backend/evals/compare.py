"""Show the last two results of one eval side by side.

Run from the backend folder:   python evals/compare.py retrieval
"""
import json
import sys
from pathlib import Path

kind = sys.argv[1] if len(sys.argv) > 1 else "retrieval"
files = sorted((Path(__file__).parent / "results").glob(f"*-{kind}*.json"))
if len(files) < 2:
    sys.exit(f"Need at least two '{kind}' results files to compare; found {len(files)}.")
before, after = (json.loads(f.read_text(encoding="utf-8"))["summary"] for f in files[-2:])
print(f"{'metric':<22}{files[-2].stem[:30]:>32}{files[-1].stem[:30]:>32}")
for key, old in before.items():
    new = after.get(key)
    if isinstance(old, (int, float)) and not isinstance(old, bool) and isinstance(new, (int, float)):
        print(f"{key:<22}{old:>32}{new:>32}")
