"""What is on. The stations' own programmes can't be read by a browser (Emkay on a phone), so a job in this repo
(tools/fetch_guide.py, .github/workflows/guide.yml) reads them and puts them together in one small file, guide.json on
the branch "guide". The skill reads that. {"made": time, "channels": {id: [[start, end or null, title]]}}, UTC seconds."""
import datetime
import html
import re

ADDRESS = "https://raw.githubusercontent.com/emkay-voice/ovos-tv-provider-public/guide/guide.json"
UN = "https://webtv.un.org/en/schedule/{day}"
EU = "https://8hwk2cyeyb.execute-api.eu-west-1.amazonaws.com/parrotfish-prod/ebs/grid?channelName={name}&dateFrom={day}&dateTo={day}"
#: a programme whose end is not known counts as on for this long (seconds)
UNKNOWN_END = 2 * 3600


def text(markup):
    return " ".join(html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", markup or ""))).split())


def read_un(page):
    """The UN's schedule page for one day. Its times say -05:00 or -04:00 (New York), but are UTC: the meeting at
    10 am in New York stands as 15:00:00-05:00."""
    found = []
    for row in page.split('mediaun-timezone"')[1:]:
        when = re.search(r">\s*(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)", row)
        title = re.search(r"media-asset__title\">(.*?)</a>", row, re.S)
        if not when or not title:
            continue
        start = int(datetime.datetime.fromisoformat(when[1]).replace(tzinfo=datetime.timezone.utc).timestamp())
        length = re.search(r"badge-dark\">\s*(\d+):(\d\d):(\d\d)", row)
        end = start + int(length[1]) * 3600 + int(length[2]) * 60 + int(length[3]) if length else None
        found.append([start, end, text(title[1])])
    return tidy(found)


def read_eu(grid):
    """The answer of the EU's schedule for one channel and day."""
    found = []
    for day in grid:
        for p in day.get("programs") or []:
            titles = {t.get("language"): text(t.get("content")) for t in p.get("titles") or []}
            title = titles.get("EN") or next(iter(titles.values()), "")
            if p.get("status") == "PUBLISHED" and title and p.get("startDatetime"):
                start = int(datetime.datetime.fromisoformat(p["startDatetime"].replace("Z", "+00:00")).timestamp())
                found.append([start, start + round(p["duration"]) if p.get("duration") else None, title])
    return tidy(found)


def tidy(programmes):
    """In order, each once."""
    out = []
    for p in sorted(programmes, key=lambda p: (p[0], p[2])):
        if p not in out:
            out.append(p)
    return out

