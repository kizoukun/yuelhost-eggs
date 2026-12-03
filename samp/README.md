# GTA SA-MP 0.3.7 (samp03svr)

The original SA-MP 0.3.7 R2-1 Linux server, for gamemodes and plugins that do not run on [open.mp](../openmp).

`files.sa-mp.com` is offline. The installer downloads `samp037svr_R2-1.tar.gz` from the [files.sa-mp.com archive mirror](https://github.com/KrustyKoyle/files.sa-mp.com-Archive) and refuses to install unless its SHA-256 matches the one published in [BigETI/samp-hashes](https://github.com/BigETI/samp-hashes).

- Image: `ghcr.io/parkervcp/games:samp` (32-bit runtime).
- The panel writes `port` in `server.cfg` on every start. The first install sets a random `rcon_password`.
- A reinstall replaces `samp03svr`, `samp-npc` and `announce` and keeps `server.cfg`, gamemodes, filterscripts, plugins and scriptfiles.

The egg is generated: edit `install.sh` or `build_egg.py`, then run `python3 samp/build_egg.py`.
