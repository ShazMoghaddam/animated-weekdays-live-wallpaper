![Animated Weekdays: a live wallpaper showing the word WEDNESDAY in heavy white letters on black](docs/banner.png)

# Animated Weekdays

**The day of the week, breathing on your screen.**

[![Check](https://github.com/ShazMoghaddam/animated-weekdays-live-wallpaper/actions/workflows/check.yml/badge.svg)](https://github.com/ShazMoghaddam/animated-weekdays-live-wallpaper/actions/workflows/check.yml)
[![Deploy site](https://github.com/ShazMoghaddam/animated-weekdays-live-wallpaper/actions/workflows/pages.yml/badge.svg)](https://github.com/ShazMoghaddam/animated-weekdays-live-wallpaper/actions/workflows/pages.yml)
[![MIT licence](https://img.shields.io/badge/licence-MIT-blue)](LICENSE)

Animated Weekdays is a live wallpaper that shows today's name in big, heavy letters that stretch and settle like they're breathing. Set it as your desktop wallpaper on a Mac or Windows PC, or put it full screen on any spare display. It's one web page with nothing to install, and it runs offline.

**[Open the wallpaper](https://shazmoghaddam.github.io/animated-weekdays-live-wallpaper/wallpaper/)**, or visit the [site](https://shazmoghaddam.github.io/animated-weekdays-live-wallpaper/) for a live preview and setup steps.

![The wallpaper on a desktop: WEDNESDAY mid-breath, with a small clock and date in the top right](docs/wallpaper.png)

- **Always today.** It shows the real day and turns over at midnight by itself, so it stays right even if it runs for weeks. Tap any day in Settings to preview it.
- **Breathing letters.** Each letter stretches and settles on its own slow rhythm, so the word never moves the same way twice. Tap the word to pause it.
- **Seven languages.** English, French, German, Spanish, Japanese, Persian and Hebrew, each in a typeface made for its script, with right-to-left text handled properly.
- **Your look.** Any background and text colour, 15+ display fonts from magazine to army stencil to digital clock, and a dimmer for a softer screen at night.
- **A clock, your way.** Time and date in the corner, in 24-hour or 12-hour time, or hidden.
- **Nothing in the way.** The corner buttons and the pointer fade out after three seconds, and come back when you move the mouse, tap or press a key.
- **Share a look.** Copy a link that opens the wallpaper with your font, colours, language and clock.
- **Any screen.** The word sizes itself to fit, from a phone to a 4K monitor, and stays sharp on Retina and high-resolution displays.
- **Stays awake.** The screen doesn't sleep or switch to the screensaver while the wallpaper is showing in a browser tab, in browsers that support it.
- **Offline and private.** One file with the fonts built in. No accounts, no tracking and no network requests.

![The word MONDAY in all the display fonts, from Inter to DSEG14](docs/fonts.png)

![Wednesday in Persian, Japanese and Hebrew](docs/languages.png)

## Contents

- [Set it as your wallpaper](#set-it-as-your-wallpaper)
- [Using it](#using-it)
- [Run it yourself](#run-it-yourself)
- [How it works](#how-it-works)
- [Development](#development)
- [Credits](#credits)
- [Licence](#licence)

## Set it as your wallpaper

Both apps below can load the wallpaper straight from its web address:

```
https://shazmoghaddam.github.io/animated-weekdays-live-wallpaper/wallpaper/
```

- **Mac:** install [Plash](https://sindresorhus.com/plash), free from the Mac App Store. Choose Add Website from its menu bar icon and paste the address. The wallpaper sits behind your windows and icons.
- **Windows:** install [Lively Wallpaper](https://www.rocksdanister.com/lively/), free from the Microsoft Store. Press the plus button, paste the address and press the arrow.
- **Any screen:** open the wallpaper in any browser and press the full screen button in the bottom right. The screen stays awake while it's showing. Good for a second monitor, a tablet or a TV.
- **Offline:** download [`Animated-Weekdays-Live-Wallpaper.html`](Animated-Weekdays-Live-Wallpaper.html) and open it from your computer (Lively can also use the file directly). It needs no internet at all.

## Using it

| Control | Where | What it does |
| --- | --- | --- |
| Settings | Bottom left | Opens the panel below. Fades out when idle |
| Full screen | Bottom right | Full screen on or off. Fades out when idle (hidden on iPhone, which doesn't allow it) |
| The word | Anywhere on it | Pauses or resumes the breathing. On touch, if the buttons are hidden, the first tap brings them back |
| <kbd>Esc</kbd> | | Closes Settings |

### Settings

- **Day:** tap any day to preview it. The dot marks today. Previews aren't saved, so the wallpaper always opens on today.
- **Font:** a dropdown with every name in its own typeface. The arrow keys try each one on the word straight away.

  | Style | Fonts |
  | --- | --- |
  | Clean | Inter, Poppins, Montserrat |
  | Tall | Oswald Light, Smooch Sans, Sofia Sans Extra Condensed |
  | Classic | Bodoni Moda, Limelight |
  | Retro | Shrikhand, Monoton, Rubik Mono |
  | Stencil | Stardos Stencil, Allerta Stencil, Black Ops |
  | Dots and digital | Doto, Codystar, DSEG14 (a segment display, so accents are left off) |

- **Language:** seven languages. Japanese, Persian and Hebrew use their own typeface, so the font choice is set by the language.
- **Breathing motion:** on or off.
- **Colours:** any background and text colour.
- **Dim:** darkens the word and background by up to 50%, for night time. The clock stays bright.
- **Clock:** show or hide it, and choose 24-hour or 12-hour time.
- **Copy link to this look:** copies a link that carries your settings (on a phone it opens the share sheet). Opening one doesn't replace the other person's saved settings until they change something themselves.

Everything except the previewed day is saved in your browser, so it opens the way you left it. If your device asks for reduced motion, shared looks open without the breathing.

![Settings open with the font dropdown showing, over a dark blue background and lime text in Bodoni Moda](docs/settings.png)

## Run it yourself

The wallpaper is a single file, so you can open `Animated-Weekdays-Live-Wallpaper.html` straight from the repo in any browser.

To preview the whole site exactly as GitHub Pages serves it:

```sh
sh scripts/build-site.sh serve
# then open http://localhost:8000
```

## How it works

The word is drawn on a canvas at the screen's full pixel density. With breathing on, each letter gets its own horizontal and vertical stretch from two slow sine waves, seeded by the golden angle so no two letters share a rhythm. Letters are placed by their normal widths and stretched around their own centres, so the word stays put while it breathes. Persian words breathe as a whole, because their letters join up.

```
Animated-Weekdays-Live-Wallpaper.html   the wallpaper: markup, styles, languages, drawing, settings, fonts
site/                                   the landing page, its styles and font
scripts/build-site.sh                   assembles the site into _site/ (used by the Pages workflow)
scripts/embed-fonts.py                  builds the fonts into the wallpaper, cut down to the characters it uses
scripts/smoke-test.py                   checks every language at every size (used by the Check workflow)
docs/                                   README images, banner, social preview and the script that renders them
android/                                the Android live wallpaper app (separate, unchanged)
```

## Development

There's no build step for the code: edit the HTML file and reload. See [CONTRIBUTING.md](CONTRIBUTING.md) for adding languages and fonts, and [CHANGELOG.md](CHANGELOG.md) for what changed in each version.

Before opening a pull request, run the same check as CI:

```sh
pip install playwright && playwright install chromium
python3 scripts/smoke-test.py
```

To refresh the README images and social preview after a visual change:

```sh
python3 docs/capture.py
```

## Credits

Typefaces Inter, Poppins, Montserrat, Rubik Mono One, Monoton, Bodoni Moda, Oswald, Smooch Sans, Sofia Sans Extra Condensed, Shrikhand, Limelight, Stardos Stencil, Allerta Stencil, Black Ops One, Doto, Codystar, DSEG14 (by keshikan), Reem Kufi, Noto Sans Hebrew and Noto Sans JP, all under the SIL Open Font License and embedded in the page. Wallpaper apps [Plash](https://sindresorhus.com/plash) by Sindre Sorhus and [Lively Wallpaper](https://www.rocksdanister.com/lively/) by rocksdanister.

## Licence

[MIT](LICENSE)

---

Created by **Shaz Moghaddam** · London
[Website](https://shazmoghaddam.github.io/) · [LinkedIn](https://www.linkedin.com/in/shazmoghaddam/)
