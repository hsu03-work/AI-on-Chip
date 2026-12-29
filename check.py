"""Independent arithmetic checks for the portfolio. Python 3.9+."""
from pathlib import Path
import csv

def center(x):
    # Interpret the toggled byte as an 8-bit signed integer.
    byte = x ^ 0x80
    return byte if byte < 128 else byte - 256

def main():
    assert all(center(x) == x - 128 for x in range(256))
    print("Verified zero-point conversion for all 256 input bytes.")
    with Path(__file__).with_name("cycles.csv").open() as f:
        for row in csv.DictReader(f):
            for source in ("report", "log"):
                baseline = int(row[source + "_original"])
                updated = int(row[source + "_optimized"])
                print(f"{row['operator']:24} {source:7} {1-updated/baseline:.2%} fewer cycles")

if __name__ == "__main__":
    main()
