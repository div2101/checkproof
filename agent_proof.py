import json, os, sys, time, urllib.request, urllib.error
from pathlib import Path

MODEL = "gemini-3.5-flash-lite"
KEY = os.environ["GEMINI_API_KEY"]
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
root = Path(__file__).parent

def ask(history):
    body = json.dumps({
        "contents": history,
        "generationConfig": {"responseMimeType": "application/json"},
    }).encode()
    headers = {"Content-Type": "application/json", "x-goog-api-key": KEY}
    for attempt in range(4):
        try:
            request = urllib.request.Request(URL, body, headers)
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.load(response)
            parts = data["candidates"][0]["content"]["parts"]
            return "".join(p.get("text", "") for p in parts if not p.get("thought"))
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 503) or attempt == 3:
                print(error.read().decode())
                raise
            print("Busy, waiting 40 seconds...")
            time.sleep(40)

def run(case):
    folder = root / "cases" / case
    files = sorted(p.name for p in folder.iterdir())
    prompt = f"""You are a financial due diligence agent.
Check whether the revenue-related claims in the pitch deck are correct.
Available files: {files}
Reply with ONE JSON object each turn, either:
{{"action": "open_file", "file": "<name>"}}
or, when finished:
{{"action": "final", "mismatch": true or false, "claim": "<what you verified>",
  "checked_files": ["<name>"], "explanation": "<short reason>"}}
  If you added numbers, also include "sum": {{"values": [numbers], "result": number}} in the final object."""

    history = [{"role": "user", "parts": [{"text": prompt}]}]
    trace = {"case": case, "model": MODEL, "opened": [], "final": None}

    for step in range(12):
        reply = ask(history)
        print(reply)
        move = json.loads(reply)
        history.append({"role": "model", "parts": [{"text": reply}]})
        if move["action"] == "final":
            missing = [f for f in files if f not in trace["opened"]]
            if missing:
                history.append({"role": "user", "parts": [{"text": f"Rejected. Open these first: {missing}"}]})
                continue
            s = move.get("sum")
            if s and abs(sum(s["values"]) - s["result"]) > 0.01:
                trace.setdefault("bad_sums", []).append(s)
                history.append({"role": "user", "parts": [{"text": "Rejected. Your sum is wrong. Recalculate and reconsider."}]})
                continue            
            trace["final"] = move
            break
        name = move.get("file")
        if name in files:
            trace["opened"].append(name)
            result = (folder / name).read_text(encoding="utf-8")
        else:
            result = "Error: no such file"
        history.append({"role": "user", "parts": [{"text": result}]})

    (root / "traces_proof").mkdir(exist_ok=True)
    (root / "traces_proof" / f"{case}.json").write_text(json.dumps(trace, indent=2))
    print("Saved trace for", case)

run(sys.argv[1])