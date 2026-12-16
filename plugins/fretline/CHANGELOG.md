# Changelog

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
