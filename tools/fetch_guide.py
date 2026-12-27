"""Read the stations' programmes for yesterday, today and the coming week, and write guide.json.
A station that doesn't answer keeps what the last guide.json had. python tools/fetch_guide.py old.json new.json"""
import datetime
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import guide  # noqa: E402

AGENT = {"User-Agent": "ovos-tv-provider-public guide (+https://github.com/emkay-voice/ovos-tv-provider-public)"}


def get(address):
    with urllib.request.urlopen(urllib.request.Request(address, headers=AGENT), timeout=60) as answer:
        time.sleep(1)
        return answer.read().decode("utf-8")


def main(old, new):
    today = datetime.datetime.now(datetime.timezone.utc).date()
    days = [today + datetime.timedelta(days=d) for d in range(-1, 8)]
    before = json.loads(Path(old).read_text("utf-8"))["channels"] if Path(old).is_file() else {}
    stations = {
        "un": lambda d: guide.read_un(get(guide.UN.format(day=d.isoformat()))),
        "eu": lambda d: guide.read_eu(json.loads(get(guide.EU.format(name="EBS", day=d.strftime("%Y%m%d"))))),
        "euplus": lambda d: guide.read_eu(json.loads(get(guide.EU.format(name="EBSPLUS", day=d.strftime("%Y%m%d")))))}
    channels, failed = {}, []
    for channel, read in stations.items():
        try:
            channels[channel] = guide.tidy([p for d in days for p in read(d)])
        except Exception as e:  # noqa: BLE001 - one station down must not empty the others
            print(f"{channel}: {e}")
            failed.append(channel)
            channels[channel] = before.get(channel, [])
        print(channel, len(channels[channel]), "programmes")
    Path(new).write_text(json.dumps({"made": int(time.time()), "channels": channels}, ensure_ascii=False), "utf-8")
    return len(failed) == len(stations)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
