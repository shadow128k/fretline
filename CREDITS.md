# Credits and licences

Fretline is derived from code in the fee[dB]ack project (formerly Slopsmith) and is released under
**AGPL-3.0** (see `LICENSE`). Anyone who uses or hosts it must offer the source under the same terms.
Original headers and notices are kept in `screen.js`.

| Plugin | Derived from | Licence here |
|---|---|---|
| Fretline (drums half) | bundled "3D Drum Highway" (`drum_highway_3d`) | AGPL-3.0 |
| Fretline (guitar half) | bundled "3D Highway" (`highway_3d`) | AGPL-3.0 |
| Split Screen (modified copy) | bundled "Split Screen" v1.11.0 | **unverified**, none claimed; see its `NOTICE.md` |

The AGPL status of the upstream 3D plugins was taken from the bundled copies and could not be re-checked against upstream.

## Upstream
- **fee[dB]ack** (host app and bundled plugins): https://github.com/got-feedback/feedBack. Copyright holders: see that repo.
- **Slopsmith**: earlier name of the same project; code still uses `slopsmith` names/APIs.
- **joel**: the 3D Highway header credits "joel" for the prototype's visual layer (vibrant palette, glowing strings, fret heat, dynamic lane, chord boxes, connector labels, board projection, outline+core note meshes).
- **slopsmith-plugin-drums**: MIDI/synth drum code is "ported verbatim" from it (see `screen.js`).
- **Three.js** (MIT), loaded from the host app / jsDelivr. Not bundled.
- **Rocksmith 2014**: "Colorblind" palette derived from its colourblind mode (colour values only).

## Inspiration (no code copied)
Clone Hero and YARG (layout, colours, hit window, calibration idea); Rock Band / Guitar Hero (gem styles).
All are trademarks of their owners; no affiliation implied.

## This work
Clone-Hero-style drum layout, scoring and calibration, plus the tunable guitar view: Shawn (GitHub: shadow128k), built with Claude (Anthropic).
