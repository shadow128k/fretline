# Changelog

## Unreleased
- Guitar: note positions are published for other plugins in the same format as the built-in 3D Highway, so the Highway Notation plugin shows its note letters on Fretline.

## 1.1.0
- Drums: lyrics banner.
- Drums: star power and solos from the song pack's clonehero_markers.json (new routes.py, new Settings checkbox).
- Drums: the cyan scoring line is hidden.
- Calibration: the Video test no longer overwrites your hit delay.

## 1.0.5
- The FPS readout no longer stays on screen in the menu.
- Performance: ships the exact setup tested as fixing the frame rate, including a small frame-rate log stored on your computer only.

## 1.0.4
- Performance: smoother drawing, and views that are no longer on screen stop running.
- Drums: Bloom strength slider, FPS counter, notes no longer cut off early at the far end of the lane.
- Calibration: A/V offset is saved to the game's own setting.
- "Fretline Drums" picker entry is now built into the main plugin.
- A small build tag shows in the bottom-left corner.

## 1.0.3
- Drums: gem size slider; ghost note halo and Ghost opacity slider; open hi-hat unchanged.
- Drums: new Settings panel (lane length, chrome glow, calibration buttons); Settings buttons now consistent.
- Guitar: hit window band lies flat on the fretboard; new headless-style guitar head.

## 1.0.2
- Picker name is "Fretline" again. New separate "Fretline Drums" entry (plugin `fretline_drums`) that always shows drums.
- Split Screen: each panel now picks drums or guitar from its own song part.

## 1.0.1
- Picker name is now "Fretline (drums + guitar)"; new View setting (Auto / Drums / Guitar).

## 1.0.0
- First merged release: 4-Lane Drum Highway 0.9.14 + Better 3D Views 0.7.13 in one plugin (id `fretline`).
- Single renderer that picks drums or guitar from the active arrangement. Each code base keeps its own scope, `window.*` helpers and localStorage keys.
- MIDI capability requester / audio participant ids changed to `fretline`.
