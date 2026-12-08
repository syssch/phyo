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

## Features

- Embedded YouTube theater player with module playlist sidebar and previous/next episode navigation
- Per-device study progress tracking (`localStorage`) with continue-watching shortcut and unwatched filter
- Instant search across all lessons and modules
- Direct shareable links to individual lessons (`#v=<videoId>`) or modules (`#m=PA2`)
- Responsive desktop, tablet, and phone layouts

## Adding or Updating Playlists

1. Edit `playlists.json` to add a new YouTube playlist ID, code, track (`math` or `physics`), and short summary.
2. Run:
   ```bash
   python3 scripts/sync_playlists.py
   ```
3. Commit and push `playlists.json`, `data/courses.json`, and `data/courses.js` to `main`. GitHub Pages updates automatically.
