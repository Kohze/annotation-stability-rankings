"""Check selected reported results from the packaged figure tables using Python 3."""
import csv
from pathlib import Path
from math import isclose

folder = Path(__file__).resolve().parent
def table(name):
    with (folder / "figures" / (name + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def check(label, observed, expected):
    if not isclose(observed, expected, rel_tol=0, abs_tol=0.005):
        raise ValueError(f"{label} gave {observed}, expected {expected}")
    print(label, observed)

x = table("fig1_counts")[0]
check("Shared starts per million", 1e6 * (int(x["shared_f"]) - int(x["shared_b"])) / int(x["shared"]), 62.75)
check("Own starts per million", 1e6 * (int(x["switch_f"]) / int(x["full"]) - int(x["switch_b"]) / int(x["basic"])), -114.01)
