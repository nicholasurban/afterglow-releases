# Afterglow for Mac

Afterglow warms your screens after sunset and cools them back at sunrise, on every display, on a schedule you set. It lives in the menu bar.

- Profiles for day, evening, night and sleep, each with its own color temperature and brightness
- Follows sunrise and sunset in your city, with gradual fades
- Different settings for each screen
- Eye breaks, dithering control and other display health tools, all optional
- Pause or wind down to sleep from the menu bar

## Download

Download [Afterglow.dmg](https://github.com/nicholasurban/afterglow-releases/releases/latest/download/Afterglow.dmg) (all versions: [Releases](https://github.com/nicholasurban/afterglow-releases/releases)). Open it and drag Afterglow to Applications.

Requires a Mac with Apple Silicon (M1 or later) and macOS 14 Sonoma or later.

Afterglow is signed and notarized by Apple.

## Privacy

Your location, schedules and settings stay on your Mac. There are no analytics or ads. The free version needs no account; paid features use an Outliyr account for licensing.

Optional crash reports are on by default. Turn them off in Settings > General > "Share crash reports".

Reports contain only technical details: your Mac model, macOS and Afterglow versions, number of displays, and an error code or crash trace. They never contain your location, app or window names, websites, settings, file paths or your name.

## License

Natural is free on every screen. Every other feature is [one payment](https://outliyr.com/afterglow/). See [LICENSE](LICENSE).

Made by Outliyr.

## Changing the page

Run `python3 scripts/check-spacing.py` before merging any `index.html` change (needs Python Playwright). It fails on cramped spacing or sideways scroll at 390 px and 1280 px.
