"""The channels say who sends them and why, in every language, and what is on comes from the guide."""
import json

import pytest
from conftest import ROOT
from ovos_media_provider_tv.provider import PLAYER, fits

from ovos_tv_provider_public import AGAIN, CHANNELS, FRESH, PublicProvider, guide

LANGS = sorted(p.name for p in (ROOT / "locale").iterdir())


@pytest.fixture
def tv():
    p = PublicProvider()
    p.asked = 0

    def ask():
        p.asked += 1
        return {"channels": {"eu": [[1000, 2000, "A debate"], [2000, 0, "A vote"], [900000, 0, "Later"]], "un": []}}
    p._ask = ask
    return p


@pytest.mark.parametrize("lang", LANGS)
def test_channels(tv, lang):
    channels = tv.channels(lang, "DK")
    assert len(LANGS) == 14 and [c.id for c in channels] == [c["id"] for c in CHANNELS]
    assert not any(fits(c) for c in channels) and all(c.says and c.site.startswith("https://") for c in channels)


def test_the_un_is_its_own_player(tv):
    un = tv.channels("en-US", "US")[0]
    assert un.kind == PLAYER and "kaltura.com" in un.url and ".m3u8" not in un.url


def test_programmes(tv):
    assert [p.title for p in tv.programmes("eu", 1500, 1600, "en-US")] == ["A debate"]
    assert [p.title for p in tv.programmes("eu", 1500, 2500, "en-US")] == ["A debate", "A vote"]
    assert [p.title for p in tv.programmes("eu", 2000 + guide.UNKNOWN_END, 800000, "en-US")] == []
    assert tv.programmes("un", 0, 10, "en-US") == [] and tv.asked == 1
    assert FRESH > AGAIN


def test_offline(tv):
    tv._ask = lambda: 1 / 0
    assert tv.programmes("eu", 0, 9999, "en-US") == []


def test_the_channels_are_plain_data():
    assert json.loads((ROOT / "channels.json").read_text(encoding="utf-8"))
