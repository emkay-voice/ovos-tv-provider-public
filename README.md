# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-tv-provider-public/main/icon.png' card_color='#006978' width='50' height='50' style='vertical-align:bottom'/> UN & EU for TV

The United Nations' and the European Union's own television, for [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv).
Made for [Emkay](https://emkay.ai), works on any OpenVoiceOS with a screen that shows web pages.

"Play …" works with that alone. [ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) adds the rest of a television: "show …", "next channel", what is on, and other rooms.

This is an alpha.

| Channel | Sent by | Shown as |
|---|---|---|
| UN TV | [UN Web TV](https://webtv.un.org) | the UN's own player |
| EU TV | [the European Commission's audiovisual service, EbS](https://audiovisual.ec.europa.eu/en/ebs) | a stream, with the interpreters' languages to choose from |
| EU TV Plus | the same, EbS+ | a stream |

Say "show UN TV", "switch to EU TV" or "what is on EU TV?".

## Why it is made like this

**Each sender decides how its television may be shown, so they are not shown alike.**

**The UN** offers its player to be put on other pages, and that is what you see: the UN's page, unchanged. We add one
thing to its address, that it starts by itself. The UN's
[terms](https://www.un.org/en/about-us/copyright) ask for an agreement before its material is used in other ways, so we don't
take the stream out of the player, although it could be done. That has a price: the channel can't have the television's own
buttons on it, so you change channel by voice. If the UN allows the stream to be used directly, it becomes a channel like the others.

**The EU** lets its material be reused when the source is named
([decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj)), so its stream is shown directly, with the source on the
screen. Some of what is sent may belong to others; then their rules count.

**Folketinget**, the Danish parliament, also offers a player to embed, on terms of its own. It comes when we have its code to use unchanged.

This is our reading of the terms, not legal advice. Do you send one of these, and want it otherwise?
[Say so](https://github.com/emkay-voice/ovos-tv-provider-public/issues).

## What is on

The programmes come from the UN's and the EU's own schedules. A browser isn't allowed to read them, so a workflow in this
repo does it every four hours and puts them in `guide.json` on the branch
[guide](https://github.com/emkay-voice/ovos-tv-provider-public/tree/guide). That file is all the provider asks for, at
most once an hour. The titles are as the senders write them, mostly in English. The UN's schedule is of
its meetings, and not every one of them is on the channel that sends day and night.

## Privacy

The picture comes straight from the sender to the screen, so the sender – and for the UN also Kaltura, which runs its player –
sees the device's internet address. GitHub sees that a device reads the programmes.

## Another channel

Add it to `channels.json` with its sender and why it may be shown, and its names to `locale/*/channels.json`.
`python tools/check_channels.py` asks whether every channel still answers.

## Tags

#television #unitednations #europeanunion #news #emkay

## Questions and ideas

Ask or share an idea in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-tv-provider-public/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen. That is the provider; the
programmes belong to those who send them. It is not made by or connected with the United Nations or the European Union.
