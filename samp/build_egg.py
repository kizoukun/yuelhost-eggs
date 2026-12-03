import json
from datetime import datetime, timezone
from pathlib import Path

here = Path(__file__).parent

egg = {
    "_comment": "DO NOT EDIT: FILE GENERATED AUTOMATICALLY BY PTERODACTYL PANEL - PTERODACTYL.IO",
    "meta": {
        "version": "PTDL_v2",
        "update_url": "https://raw.githubusercontent.com/kizoukun/yuelhost-eggs/main/samp/egg-samp.json",
    },
    "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "name": "GTA SA-MP 0.3.7 (samp03svr)",
    "author": "kizoukungaming@gmail.com",
    "description": (
        "Original SA-MP 0.3.7 R2-1 Linux server (samp03svr), for gamemodes and plugins that need it instead of open.mp.\n\n"
        "files.sa-mp.com is offline; the installer downloads the archive from a GitHub mirror and checks its SHA-256."
    ),
    "features": None,
    "docker_images": {"ghcr.io/parkervcp/games:samp": "ghcr.io/parkervcp/games:samp"},
    "file_denylist": [],
    "startup": "./samp03svr",
    "config": {
        "files": json.dumps({
            "server.cfg": {
                "parser": "file",
                "find": {"port": "port {{server.build.default.port}}"},
            }
        }, indent=4),
        "startup": json.dumps({"done": "Started server on"}, indent=4),
        "logs": "{}",
        "stop": "^C",
    },
    "scripts": {
        "installation": {
            "script": (here / "install.sh").read_text(),
            "container": "ghcr.io/parkervcp/installers:debian",
            "entrypoint": "bash",
        }
    },
    "variables": [],
}

(here / "egg-samp.json").write_text(json.dumps(egg, indent=4) + "\n")
print("wrote", here / "egg-samp.json")
