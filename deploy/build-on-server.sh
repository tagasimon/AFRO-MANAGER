#!/usr/bin/env bash
# Build the Afro Manager image on this server, straight from GitHub.
# Use this instead of (or until) the GitHub Actions build.
#
#   First time:  git clone https://github.com/tagasimon/AFRO-MANAGER.git /root/afro-manager
#                bash /root/afro-manager/deploy/build-on-server.sh
#   After that:  bash /root/afro-manager/deploy/build-on-server.sh
set -euo pipefail

REPO_URL="https://github.com/tagasimon/AFRO-MANAGER.git"
DIR="/root/afro-manager"
IMAGE="afromanager:local"

if [ -d "$DIR/.git" ]; then
  echo "Updating $DIR from GitHub..."
  git -C "$DIR" pull --ff-only
else
  echo "Downloading the code to $DIR..."
  git clone "$REPO_URL" "$DIR"
fi

echo "Building $IMAGE..."
docker build -t "$IMAGE" "$DIR/erp"

cat <<MSG

Built $IMAGE from commit $(git -C "$DIR" rev-parse --short HEAD).

Next:
  1. In Coolify, click Redeploy on the Afro Manager resource.
  2. If logos, colours or ERPNext changed, apply them to every business:
       B=\$(docker ps --filter label=com.docker.compose.service=backend --format '{{.Names}} {{.Image}}' | awk '\$2 ~ /afromanager/ {print \$1; exit}')
       docker exec \$B bench --site all migrate
MSG
