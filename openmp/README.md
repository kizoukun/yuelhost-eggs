# GTA SA-MP (open.mp)

[open.mp](https://open.mp) server for GTA San Andreas multiplayer. It runs SA-MP 0.3.7 gamemodes and accepts SA-MP 0.3.7 clients.

This egg replaces the SA-MP egg from parkervcp/eggs, whose install script downloads from `files.sa-mp.com`. That host no longer resolves, so the old egg installs nothing.

- Image: `ghcr.io/parkervcp/games:samp` (32-bit runtime).
- `omp-server` needs `libatomic.so.1` (i386), which that image does not ship. The installer copies it from Debian's `libatomic1:i386` into `./lib`, and the startup runs `LD_LIBRARY_PATH=./lib ./omp-server`.
- The panel writes the server port into `config.json` (`network.port`) on every start.
- A reinstall replaces `omp-server` and `components/` and keeps `config.json`, gamemodes, filterscripts and scriptfiles.

The egg is generated: edit `install.sh` or `build_egg.py`, then run `python3 openmp/build_egg.py`.
