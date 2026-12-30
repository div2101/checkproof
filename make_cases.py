import json
from pathlib import Path

root = Path(__file__).parent

def make(name, files, mismatch):
    folder = root / "cases" / name
    folder.mkdir(parents=True, exist_ok=True)
    for filename, text in files.items():
        (folder / filename).write_text(text)
    answer = {"mismatch": mismatch, "required_files": list(files)}
    (root / "answers" / f"{name}.json").write_text(json.dumps(answer))
    print("Created", name)

make("case1", {
    "pitch_deck.txt": "Nova Foods (fictional). FY2026 revenue: Rs 120 crore.",
    "financials.csv": "year,revenue_crore\nFY2026,102\n",
}, True)

make("case2", {
    "pitch_deck.txt": "Blue Leaf (fictional). FY2026 revenue: Rs 80 crore.",
    "financials.csv": "year,revenue_crore\nFY2026,80\n",
}, False)

make("case3", {
    "pitch_deck.txt": "Kite Soft (fictional). Our largest customer is 10% of revenue.",
    "customers.csv": "customer,revenue_crore\nAlpha,30\nBeta,25\nGamma,25\nDelta,20\n",
}, True)

make("case4", {
    "pitch_deck.txt": "River Tools (fictional). FY2026 revenue: Rs 50 crore.",
    "financials.csv": "year,revenue_lakh\nFY2026,5000\n",
}, False)

make("case5", {
    "pitch_deck.txt": "Sun Cart (fictional). FY2026 revenue: Rs 90 crore.",
    "financials.csv": "year,revenue_crore\nFY2026,90\n",
    "audit_note.txt": "FY2026 revenue was restated from Rs 90 crore to Rs 72 crore.",
}, True)