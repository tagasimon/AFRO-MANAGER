#!/usr/bin/env bash
# AFRO MANAGER - add a new business.
# Run on the VPS as root:   ./new-tenant.sh kazinga-lodge
# Result: https://kazinga-lodge.afromanager.net with its own database.
set -euo pipefail

DOMAIN="afromanager.net"

name="${1:-}"
if [[ -z "$name" ]]; then
  echo "Usage: $0 <business-name>   (lowercase letters, numbers and dashes)" >&2
  exit 1
fi
if [[ ! "$name" =~ ^[a-z0-9]([a-z0-9-]*[a-z0-9])?$ ]]; then
  echo "Invalid name '$name': use lowercase letters, numbers and dashes only." >&2
  exit 1
fi
# Names kept for email and other services (see docs/email-setup.md).
case "$name" in
  www|mail|send|smtp|imap|api|app|admin|status|docs|help|support|blog)
    echo "'$name' is reserved for Afro Manager's own services. Choose another name." >&2
    exit 1 ;;
esac
site="$name.$DOMAIN"

# Find the running ERPNext backend container (Coolify adds a suffix to its name).
backend="$(docker ps --filter "label=com.docker.compose.service=backend" \
  --format '{{.Names}} {{.Image}}' | awk '$2 ~ /(erpnext|afromanager)/ {print $1; exit}')"
if [[ -z "$backend" ]]; then
  echo "Could not find the running ERPNext backend container." >&2
  exit 1
fi

if docker exec "$backend" test -d "sites/$site"; then
  echo "$site already exists. Nothing done." >&2
  exit 1
fi

admin_pw="$(openssl rand -base64 24 | tr -d '/+=' | cut -c1-16)"

echo "Creating $site (about two minutes)..."
docker exec -e SITE="$site" -e ADMIN_PW="$admin_pw" "$backend" bash -c '
  set -e
  bench new-site --mariadb-user-host-login-scope=% \
    --db-root-username=root --db-root-password="$DB_ROOT_PASSWORD" \
    --admin-password="$ADMIN_PW" --install-app erpnext "$SITE"
  if [ -d apps/afromanager ]; then bench --site "$SITE" install-app afromanager; fi
  bench --site "$SITE" enable-scheduler
'

cat <<EOF

Done.
  Address:   https://$site
  Username:  Administrator
  Password:  $admin_pw

Save the password now. It is not stored anywhere else.
EOF
