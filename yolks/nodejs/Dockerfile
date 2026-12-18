# Same package set as ghcr.io/parkervcp/yolks:nodejs_*, but pinned to an exact
# Node.js release so security fixes land without waiting for upstream rebuilds.
ARG NODE_VERSION=26.15.1
FROM --platform=$TARGETOS/$TARGETARCH node:${NODE_VERSION}-trixie-slim

LABEL org.opencontainers.image.source="https://github.com/kizoukun/yuelhost-eggs"

RUN useradd -m -d /home/container container
STOPSIGNAL SIGINT

RUN apt-get update \
    && apt-get -y install --no-install-recommends \
        ffmpeg \
        iproute2 \
        git \
        sqlite3 \
        libsqlite3-dev \
        python3 \
        python3-dev \
        ca-certificates \
        dnsutils \
        tzdata \
        zip \
        tar \
        curl \
        build-essential \
        libtool \
        iputils-ping \
        libnss3 \
        tini \
    && rm -rf /var/lib/apt/lists/*

RUN npm install --global npm@latest typescript ts-node @types/node tsx \
    && npm install --global corepack --force \
    && corepack enable \
    && corepack prepare pnpm@latest --activate

USER container
ENV USER=container HOME=/home/container
WORKDIR /home/container

COPY --chown=container:container ./entrypoint.sh /entrypoint.sh

ENTRYPOINT ["/usr/bin/tini", "-g", "--"]
CMD ["/entrypoint.sh"]
