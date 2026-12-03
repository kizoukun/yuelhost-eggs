#!/bin/bash
# SA-MP 0.3.7 R2-1 Linux server (samp03svr).
# files.sa-mp.com is offline, so the archive comes from a GitHub mirror and is checked
# against the SHA-256 published in github.com/BigETI/samp-hashes.

apt update
apt install -y curl ca-certificates

SAMP_URL=https://raw.githubusercontent.com/KrustyKoyle/files.sa-mp.com-Archive/master/samp037svr_R2-1.tar.gz
SAMP_SHA256=f8ead0b15683fc34f13a7a84ba9ea7252b17c5e3161d8255364e1abedd697a53

mkdir -p /mnt/server
cd /tmp

curl -fsSL -o samp.tar.gz "${SAMP_URL}" || { echo "Download failed"; exit 1; }
echo "${SAMP_SHA256}  samp.tar.gz" | sha256sum -c - || { echo "Checksum mismatch, not installing"; exit 1; }
tar -xzf samp.tar.gz

# Binaries are always replaced, so a reinstall repairs them.
# server.cfg, gamemodes, filterscripts, plugins and scriptfiles are only added when missing.
cp -f samp03/samp03svr samp03/samp-npc samp03/announce /mnt/server/
FIRST_INSTALL=0
[ -f /mnt/server/server.cfg ] || FIRST_INSTALL=1
cp -rn samp03/. /mnt/server/
mkdir -p /mnt/server/plugins
chmod +x /mnt/server/samp03svr /mnt/server/samp-npc /mnt/server/announce

if [ "${FIRST_INSTALL}" == "1" ]; then
    RCON=$(head -c 12 /dev/urandom | od -An -tx1 | tr -d ' \n')
    sed -i "s/^rcon_password .*/rcon_password ${RCON}/" /mnt/server/server.cfg
fi

rm -rf /tmp/samp03 /tmp/samp.tar.gz

echo "-----------------------------------------"
echo "Installation completed"
echo "-----------------------------------------"
