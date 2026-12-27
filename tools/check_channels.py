"""Does every channel in channels.json still answer? A parliament that is not sitting still has a stream with a sign."""
import json
import sys
import urllib.request
from pathlib import Path

bad = 0
for c in json.loads((Path(__file__).resolve().parents[1] / "channels.json").read_text("utf-8")):
    try:
        ask = urllib.request.Request(c["url"], headers={"User-Agent": "Mozilla/5.0", "Origin": "https://app.emkay.ai"})
        with urllib.request.urlopen(ask, timeout=30) as answer:
            body = answer.read(4000).decode("utf-8", "replace")
            ok = "#EXTM3U" in body and answer.headers.get("access-control-allow-origin") if c["kind"] == "stream" else "<" in body
    except Exception as e:  # noqa: BLE001
        ok, body = False, str(e)
    print("ok  " if ok else "GONE", c["id"], "" if ok else body[:200])
    bad += not ok
sys.exit(bad)
