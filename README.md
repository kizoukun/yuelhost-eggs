# YuelHost Eggs

Pterodactyl eggs and yolks (Docker images) used on YuelHost.

## Eggs

| Egg | Image |
| --- | --- |
| [Hermes Agent](hermes_agent) | `ghcr.io/kizoukun/yolks:hermes_agent` |
| [WebHost](webhost) | `ghcr.io/kizoukun/yolks:nginx_php_<8.2-8.5>` |
| [n8n](n8n) | `ghcr.io/kizoukun/yolks:n8n` |
| [Vanilla Bedrock](minecraft_bedrock) | `ghcr.io/pelican-eggs/yolks:debian` |
| [GTA SA-MP (open.mp)](openmp) | `ghcr.io/parkervcp/games:samp` |
| [GTA SA-MP 0.3.7 (samp03svr)](samp) | `ghcr.io/parkervcp/games:samp` |

Import an egg in the panel under **Admin → Nests → Import Egg** using the `egg-*.json` file.

The Vanilla Bedrock egg is generated: edit `minecraft_bedrock/build_egg.py` or `install.sh`, then run `python3 minecraft_bedrock/build_egg.py`. Its startup line forces `transport=nethernet`, sets `server-port`, removes any `server-ip` line, writes `server-udp-ports` from the panel's `NETHERNET_UDP_PORTS`, and saves the server identity key on the first start.

## Yolks

Images live in [`yolks/`](yolks) and are built and pushed to GHCR by GitHub Actions.

| Image | Source | Tags |
| --- | --- | --- |
| `ghcr.io/kizoukun/yolks:hermes_agent` | [`yolks/hermes_agent`](yolks/hermes_agent) | `hermes_agent` (latest release), `hermes_agent_<version>` |
| `ghcr.io/kizoukun/yolks:nginx_php_<version>` | [`yolks/nginx_php`](yolks/nginx_php) | `nginx_php_8.2`, `nginx_php_8.3`, `nginx_php_8.4`, `nginx_php_8.5` |
| `ghcr.io/kizoukun/yolks:n8n` | [`yolks/n8n`](yolks/n8n) | `n8n` (latest stable release), `n8n_<version>` |
| `ghcr.io/kizoukun/yolks:nodejs_<major>` | [`yolks/nodejs`](yolks/nodejs) | `nodejs_22`, `nodejs_24`, `nodejs_26` (newest release of each line), `nodejs_<version>` |

The Hermes Agent and n8n workflows check for a new upstream release every 6 hours and can be run manually with a specific version. The Nginx PHP images are rebuilt weekly for Alpine security updates.

The Node.js images replace `ghcr.io/parkervcp/yolks:nodejs_*` with the same packages and entrypoint. The upstream tags are rebuilt rarely, so customer servers kept running Node.js releases with known vulnerabilities. The workflow checks nodejs.org every 6 hours and builds each line as soon as the official `node:<version>-trixie-slim` image is published. Node.js 20 is end-of-life and is not built.
