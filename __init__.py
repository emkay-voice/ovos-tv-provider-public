# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Public institutions' own television for ovos-media-provider-tv: the United Nations and the European Union, with what is on.
Each is shown the way its sender allows (channels.json, README.md): the UN in its own player, the EU as a stream."""
import json
import logging
import time
from pathlib import Path

from ovos_media_provider_tv.provider import Channel, Programme, TVProvider

from . import guide

LOG = logging.getLogger(__name__)
HERE = Path(__file__).parent
CHANNELS = json.loads((HERE / "channels.json").read_text(encoding="utf-8"))
#: what is on is read again after this long, and after a failure sooner (seconds)
FRESH, AGAIN = 3600, 300


class PublicProvider(TVProvider):
    name = "public"
    title = "UN & EU"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._guide, self._until = {}, 0

    def channels(self, lang, country):
        folder = HERE / "locale" / lang
        texts = json.loads(((folder if folder.is_dir() else folder.parent / "en-US") / "channels.json").read_text(encoding="utf-8"))
        return [Channel(id=c["id"], name=texts[c["id"]]["name"], says=texts[c["id"]]["names"], kind=c["kind"], sender=c["sender"],
                        why=c["why"], url=c["url"], site=c["site"]) for c in CHANNELS]

    def programmes(self, channel, start, end, lang):
        rows = self._read().get(channel) or []
        out = []
        for i, (begins, ends, title) in enumerate(rows):
            after = rows[i + 1][0] if i + 1 < len(rows) else begins + guide.UNKNOWN_END
            if begins < end and (ends or min(after, begins + guide.UNKNOWN_END)) > start:
                out.append(Programme(start=begins, end=ends, title=title))
        return out

    def _read(self):
        if time.time() > self._until:
            try:
                self._guide, self._until = self._ask()["channels"], time.time() + FRESH
            except Exception as e:  # noqa: BLE001 - offline, or no answer: the channels work without
                LOG.warning(f"no programmes for UN & EU: {e}")
                self._until = time.time() + AGAIN
        return self._guide

    @staticmethod
    def _ask():
        import requests
        answer = requests.get(guide.ADDRESS, timeout=15)
        answer.raise_for_status()
        return answer.json()
