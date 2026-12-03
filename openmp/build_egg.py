import json
from datetime import datetime, timezone
from pathlib import Path

here = Path(__file__).parent

egg = {
    "_comment": "DO NOT EDIT: FILE GENERATED AUTOMATICALLY BY PTERODACTYL PANEL - PTERODACTYL.IO",
    "meta": {
        "version": "PTDL_v2",
        "update_url": "https://raw.githubusercontent.com/kizoukun/yuelhost-eggs/main/openmp/egg-openmp.json",
    },
    "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "name": "GTA SA-MP (open.mp)",
    "author": "kizoukungaming@gmail.com",
    "description": (
        "open.mp server for GTA San Andreas multiplayer. Runs SA-MP 0.3.7 gamemodes and accepts SA-MP 0.3.7 clients.\n\n"
        "Replaces the old SA-MP egg, whose installer downloaded from files.sa-mp.com (no longer online)."
    ),
    "features": None,
    "docker_images": {"ghcr.io/parkervcp/games:samp": "ghcr.io/parkervcp/games:samp"},
    "file_denylist": [],
    "startup": "LD_LIBRARY_PATH=./lib ./omp-server",
    "config": {
        "files": json.dumps({
            "config.json": {
                "parser": "json",
                "find": {"network.port": "{{server.build.default.port}}"},
            }
        }, indent=4),
        "startup": json.dumps({"done": "started on port"}, indent=4),
        "logs": "{}",
        "stop": "exit",
    },
    "scripts": {
        "installation": {
            "script": (here / "install.sh").read_text(),
            "container": "ghcr.io/parkervcp/installers:debian",
            "entrypoint": "bash",
        }
    },
    "variables": [
        {
            "name": "open.mp Version",
            "description": "open.mp release tag, for example v1.6.7.3218. Leave as latest for the newest release. Reinstall to update.",
            "env_variable": "VERSION",
            "default_value": "latest",
            "user_viewable": True,
            "user_editable": True,
            "rules": "required|string|max:30",
            "field_type": "text",
        },
    ],
}

(here / "egg-openmp.json").write_text(json.dumps(egg, indent=4) + "\n")
print("wrote", here / "egg-openmp.json")
