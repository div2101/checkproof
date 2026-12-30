import csv, json, re
from pathlib import Path

root = Path(__file__).parent
deck = (root / "cases/case1/pitch_deck.txt").read_text()
with open(root / "cases/case1/financials.csv") as f:
    row = next(csv.DictReader(f))
answer = json.loads((root / "answers/case1.json").read_text())

claimed = float(re.search(r"Rs (\d+) crore", deck).group(1))
actual = float(row["revenue_crore"])
mismatch = claimed != actual

print("Deck:", claimed, "Financials:", actual)
print("Mismatch:", mismatch)
print("Matches answer key:", mismatch == answer["mismatch"])