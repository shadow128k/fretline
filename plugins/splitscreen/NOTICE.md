# Notice: modified copy, upstream licence unverified

This is a **modified copy** of the Split Screen plugin (v1.11.0) bundled with
fee[dB]ack (https://github.com/got-feedback/feedBack, formerly Slopsmith).
Upstream authors keep their copyright. Original README is kept as `README.md`.

**Licence status: UNVERIFIED.** The maintainers of this repo could not access the upstream
repository to read its licence or copyright holders. The original README says "MIT", but no
LICENSE file came with the copy. This repo does **not** claim any licence for this folder.
Its terms are whatever upstream's are. If you are an upstream author and want it changed or
removed, please open an issue.

**What was changed** (search `[b3d-fix]` in `screen.js`): arrangement numbers sent to the server
now use the arrangement's real `a.index` instead of its list position. Also the sideways-T drum layouts (`side-drum-*`), and `plugin.json`
name/version and a placeholder `assets/thumb.svg`. Upstream dev-only files were left out.
