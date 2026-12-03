#!/bin/bash
# open.mp server (runs SA-MP 0.3.7 gamemodes and clients).
# files.sa-mp.com is gone, so the old SA-MP egg can no longer install.

apt update
apt install -y curl ca-certificates

mkdir -p /mnt/server
cd /tmp

if [ -z "${VERSION}" ] || [ "${VERSION}" == "latest" ]; then
    DOWNLOAD_URL=https://github.com/openmultiplayer/open.mp/releases/latest/download/open.mp-linux-x86-dynssl.tar.gz
else
    DOWNLOAD_URL=https://github.com/openmultiplayer/open.mp/releases/download/${VERSION}/open.mp-linux-x86-dynssl.tar.gz
fi

echo "Downloading ${DOWNLOAD_URL}"
curl -fsSL -o openmp.tar.gz "${DOWNLOAD_URL}" || { echo "Download failed"; exit 1; }
mkdir -p openmp
tar -xzf openmp.tar.gz -C openmp

# Server binary and components are always replaced, so a reinstall updates open.mp.
# Everything else (config.json, gamemodes, filterscripts, scriptfiles, ...) is only added when missing.
cp -f openmp/Server/omp-server /mnt/server/omp-server
mkdir -p /mnt/server/components
cp -rf openmp/Server/components/. /mnt/server/components/
cp -rn openmp/Server/. /mnt/server/
chmod +x /mnt/server/omp-server

# omp-server is 32-bit and needs libatomic.so.1, which the samp runtime image does not ship.
dpkg --add-architecture i386
apt update
apt download libatomic1:i386
dpkg-deb -x libatomic1_*_i386.deb libatomic
mkdir -p /mnt/server/lib
cp -L libatomic/usr/lib/i386-linux-gnu/libatomic.so.1 /mnt/server/lib/

rm -rf /tmp/openmp /tmp/openmp.tar.gz /tmp/libatomic /tmp/libatomic1_*_i386.deb

echo "-----------------------------------------"
echo "Installation completed"
echo "-----------------------------------------"
