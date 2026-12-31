# PhO · Physics Olympiad Video Series

Live site: **https://syssch.github.io/phyo/**

A structured video course website for Sing Yin Secondary School's Physics Olympiad series by 張仕 Mr. Cheung Shi.

## Included Playlists

| Code | Module | Lessons | YouTube Playlist |
| --- | --- | ---: | --- |
| `MA1` | Mathematics for Physics Olympiad | 13 | [PLMzQl4sQ7EWA](https://www.youtube.com/playlist?list=PLMzQl4sQ7EWA) |
| `PA1` | Relative Velocity | 6 | [PLDIaKrQ1BS1I](https://www.youtube.com/playlist?list=PLDIaKrQ1BS1I) |
| `PA2` | Statics I | 6 | [PLEaVb4b-uODk](https://www.youtube.com/playlist?list=PLEaVb4b-uODk) |
| `PA3` | Statics II | 5 | [PLJ6sz21sPoZs](https://www.youtube.com/playlist?list=PLJ6sz21sPoZs) |
| `PA4` | Dynamics I | 6 | [PLRv-7Ksac-XE](https://www.youtube.com/playlist?list=PLRv-7Ksac-XE) |
| `PA5` | Dynamics II | 6 | [PLSrZm6nvc9DQ](https://www.youtube.com/playlist?list=PLSrZm6nvc9DQ) |
| `PA6` | Moments and Centre of Gravity | 6 | [PLJ7B2zb1lGw8](https://www.youtube.com/playlist?list=PLJ7B2zb1lGw8) |
| `PA7` | Liquid Pressure and Buoyancy | 6 | [PLErIbSuGzKas](https://www.youtube.com/playlist?list=PLErIbSuGzKas) |
| `PA8` | Work, Energy and Power | 7 | [PLErdDFlXam3w](https://www.youtube.com/playlist?list=PLErdDFlXam3w) |
| `PA9` | Impulse and Momentum I | 7 | [PLAhj18WsJIek](https://www.youtube.com/playlist?list=PLAhj18WsJIek) |
| `PA10` | Momentum II | 7 | [PLKSIrEdQTOf8](https://www.youtube.com/playlist?list=PLKSIrEdQTOf8) |
| `PA11` | Non-inertial Frames | 7 | [PLBjlwptA3zPw](https://www.youtube.com/playlist?list=PLBjlwptA3zPw) |
| `PA12` | Projectile Motion | 7 | [PLMAbgVXulQ64](https://www.youtube.com/playlist?list=PLMAbgVXulQ64) |
| `PA13` | Circular Motion | 7 | [PLaNQsqqvq8es](https://www.youtube.com/playlist?list=PLaNQsqqvq8es) |
| `PA14` | Gravitation I | 7 | [PLVzhjUzNWNTk](https://www.youtube.com/playlist?list=PLVzhjUzNWNTk) |
| `PA15` | Gravitation II | 7 | [PLekWR5lki5eo](https://www.youtube.com/playlist?list=PLekWR5lki5eo) |
| `PA16` | SHM I | 7 | [PLJN07u8VbXr0](https://www.youtube.com/playlist?list=PLJN07u8VbXr0) |
| `PA17` | SHM II | 8 | [PLd-Unu68k1OQ](https://www.youtube.com/playlist?list=PLd-Unu68k1OQ) |

## Features

- Embedded YouTube theater player with module playlist sidebar and previous/next episode navigation
- Student and Teacher PDF lecture notes linked directly alongside each video module and inside the player, plus a full Course Notes directory (`MA1`, `PA1`–`PA17`)
- Per-device study progress tracking (`localStorage`) with continue-watching shortcut and unwatched filter
- Instant search across all lessons, modules, and PDF notes
- Direct shareable links to individual lessons (`#v=<videoId>`), modules (`#m=PA2`), or the notes view (`#m=NOTES`)
- Responsive desktop, tablet, and phone layouts

## Adding or Updating Playlists

1. Edit `playlists.json` to add a new YouTube playlist ID, code, track (`math` or `physics`), and short summary.
2. Run:
   ```bash
   python3 scripts/sync_playlists.py
   ```
3. Commit and push `playlists.json`, `data/courses.json`, and `data/courses.js` to `main`. GitHub Pages updates automatically.
