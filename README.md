# Fretline: drums and guitar views for fee[dB]ack

> **Untested in the app by the maintainers. Use at your own risk.**
> Not affiliated with, endorsed by, or supported by fee[dB]ack, Slopsmith, Clone Hero, YARG or Rocksmith.

Fretline is a set of plugins for [fee[dB]ack](https://github.com/got-feedback/feedBack).

| Plugin | What it is | Version |
|---|---|---|
| [**Fretline**](plugins/fretline) | Drums + guitar in one plugin. Picks the drum or guitar view from the arrangement (folder `fretline`) | 1.0.2 |
| [Fretline Drums entry](plugins/fretline_drums) | Extra picker entry that always shows the drum view, e.g. for one Split Screen panel. Needs Fretline (folder `fretline_drums`) | 1.0.2 |
| [Split Screen (fixed)](plugins/splitscreen) | Modified copy of the built-in Split Screen that uses the real arrangement index. **Upstream licence unverified**, see its NOTICE.md | 1.11.0-b3d.1 |

**Install:** from the Releases page, download `fretline-installer-1.0.2.zip` (Windows installer) or
`fretline-1.0.2.zip` (unzip both folders into `%APPDATA%\feedback-desktop\plugins\`), then restart fee[dB]ack.
Split Screen uses the same folder name as the built-in (`splitscreen`). Whether a user copy overrides the built-in is untested.

Licence: AGPL-3.0 for Fretline (`LICENSE`); Split Screen see `plugins/splitscreen/NOTICE.md`. Credits: `CREDITS.md`.
