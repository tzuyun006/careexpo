"""CareExpo scheduled source checker.
This starter validates the manually verified official-source registry.
It does not scrape arbitrary sites or claim complete nationwide discovery.
For each organizer, prefer an official API/RSS/ICS/structured feed where available.
"""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import json
ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/"data"/"events.json"
def main():
    data=json.loads(FILE.read_text(encoding="utf-8"))
    ids=set()
    for e in data.get("events",[]):
        for k in ("id","name","url","categories"):
            if not e.get(k): raise SystemExit(f"Missing {k}: {e}")
        if e["id"] in ids: raise SystemExit(f"Duplicate id: {e['id']}")
        ids.add(e["id"])
        if not e["url"].startswith("https://"): raise SystemExit("Official URLs must use HTTPS")
    data["updatedAt"]=datetime.now(ZoneInfo("Asia/Taipei")).isoformat(timespec="seconds")
    FILE.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    print(f"Validated {len(ids)} curated events.")
if __name__=="__main__": main()
