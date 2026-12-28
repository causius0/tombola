# Tombola napoletana

A talking caller for tombola, the Neapolitan Christmas bingo. Press the button and a number from 1 to 90 comes out of the basket. The app calls it aloud, then tells you what it stands for in the Smorfia, the Neapolitan book of numbers, with a joke.

**[Play it at causio.si/tombola](https://causio.si/tombola)** ([mirror](https://causius0.github.io/tombola/)). Free, no sign-up, no ads, no tracking code.

[Watch a short demo with sound](docs/demo.mp4)

![A wooden number in a wicker basket, with its meaning in three languages](docs/card.png)

> **48**, *'O muorto che parla*, the dead man who talks. "If he gives you numbers, play them."

- **80 languages.** Pick one or several; they are called in the order you tap them. Includes Neapolitan with a proper accent, and Lebanese in dialect.
- **Fair.** Every number left in the basket is equally likely, and none comes out twice.
- **Remembers your game** if you close the page. Tap a called number to hear it again.
- **No build step.** Plain HTML and JavaScript. Download the repo and open `index.html`.

Some numbers are rude. That is the tradition.

## Fix or add a language

English, Spanish, French, German, Italian, Brazilian Portuguese, Lebanese and Neapolitan were written for this project with the help of AI. The rest are machine translations, and jokes suffer. Corrections from native speakers are very welcome.

Each language is one file, `text/<code>.txt`, with 90 lines of `name|remark`, for the numbers 1 to 90. Edit it and open a pull request. No need to touch the audio.

To make the recordings yourself you need [uv](https://docs.astral.sh/uv/) and ffmpeg:

```sh
cd tools
uv run --with edge-tts --with numpy record.py es   # records Spanish again
python3 build.py                                    # updates the language list
```

For a new language, add a line to `tools/languages.py` and a file in `text/`, then run the same two commands. Skip this for `nap` and `ar-LB`, whose recordings were made separately.

## Where things are

| Path | What |
| --- | --- |
| `index.html` | the whole app |
| `text/` | the meanings and jokes, one file per language |
| `lang/`, `langs.js` | made from `text/` by the tools |
| `audio/` | one recording per number and language |
| `tools/` | translating and recording |

## Licence

Code and texts: [MIT](LICENSE). **The voice recordings are not MIT**: they are for non-commercial use only, see [audio/README.md](audio/README.md).

Number meanings follow the [Smorfia](https://www.napolike.it/il-significato-dei-numeri-della-smorfia-napoletana-dall1-al-50) [lists](https://www.napolike.it/il-significato-di-tutti-i-numeri-della-smorfia-napoletana-dal-51-al-90) at Napolike; the jokes are our own.
