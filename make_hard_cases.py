import json
from pathlib import Path

root = Path(__file__).parent
lease = "Office lease renewed for three years."
hiring = "Twelve engineers were hired this year."

def make(name, files, required, mismatch):
    folder = root / "cases" / name
    folder.mkdir(parents=True, exist_ok=True)
    for filename, text in files.items():
        (folder / filename).write_text(text)
    answer = {"mismatch": mismatch, "required_files": required}
    (root / "answers" / f"{name}.json").write_text(json.dumps(answer))
    print("Created", name)

make("case6", {
    "deck.txt": "FY2026 revenue: Rs 60 crore.",
    "financials.csv": "year,revenue_crore\nFY2026,60\n",
    "doc_a.txt": lease,
    "doc_b.txt": "Board minutes: Rs 9 crore of FY2026 sales were returned and refunded. The financials do not yet deduct this.",
    "doc_c.txt": hiring,
}, ["deck.txt", "financials.csv", "doc_b.txt"], True)

make("case7", {
    "deck.txt": "All FY2026 revenue of Rs 40 crore is recurring.",
    "doc_a.txt": hiring,
    "doc_b.txt": "Contracts: annual subscriptions Rs 25 crore. One-time setup project Rs 15 crore.",
    "doc_c.txt": lease,
}, ["deck.txt", "doc_b.txt"], True)

make("case8", {
    "deck.txt": "FY2026 revenue: Rs 70 crore.",
    "doc_a.txt": "DRAFT, later replaced: FY2026 revenue Rs 65 crore.",
    "doc_b.txt": "FINAL signed audit: FY2026 revenue Rs 70 crore.",
    "doc_c.txt": lease,
}, ["deck.txt", "doc_b.txt"], False)

make("case9", {
    "deck.txt": "FY2026 revenue: Rs 48 crore.",
    "financials.csv": "year,revenue_crore\nFY2026,48\n",
    "doc_a.csv": "quarter,revenue_crore\nQ1,10\nQ2,11\nQ3,12\nQ4,12\n",
    "doc_b.txt": hiring,
}, ["deck.txt", "financials.csv", "doc_a.csv"], True)

make("case10", {
    "deck.txt": "FY2026 revenue: Rs 100 crore.",
    "financials.csv": "year,revenue_crore\nFY2026,100\n",
    "doc_a.txt": lease,
    "doc_b.txt": "Footnote: the FY2026 revenue line includes a Rs 15 crore government grant. Grants are not revenue.",
}, ["deck.txt", "financials.csv", "doc_b.txt"], True)