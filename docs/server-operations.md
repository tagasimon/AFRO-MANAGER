# Server operations

How Afro Manager runs on the Coolify server, and the commands for looking
after it. Run all commands in **Coolify > Servers > localhost > Terminal**
(the server itself, prompt `root@srv1213743:~#`), not in a container's
terminal.

## How it fits together

- One ERPNext installation (the "bench") serves every business.
- Each business is a **site** with its own database, at `name.afromanager.net`.
- Coolify runs it as the **Afro Manager** Docker Compose resource, using
  [`deploy/docker-compose.yml`](../deploy/docker-compose.yml).
- Traefik (Coolify's proxy) sends every `*.afromanager.net` address to it,
  with one wildcard HTTPS certificate issued through Cloudflare DNS.
- The image is the official ERPNext image plus the Afro Manager app in
  [`erp/`](../erp).

### Coolify environment variables

| Variable | Value |
|---|---|
| `SITE_NAME` | `demo.afromanager.net` (the first business; only used on first deploy) |
| `FRAPPE_IMAGE` | `afromanager` (built on the server) |
| `FRAPPE_VERSION` | `local` |
| `FRAPPE_PULL_POLICY` | `never` |

Coolify generates `SERVICE_PASSWORD_DB` and `SERVICE_PASSWORD_ADMIN` itself.

## Find the backend container

Most commands below start with this line, which stores the ERPNext
container's name in `$B`:

```bash
B=$(docker ps --filter label=com.docker.compose.service=backend --format '{{.Names}} {{.Image}}' | awk '$2 ~ /afromanager/ {print $1; exit}')
```

## Add a business

See [add-a-new-business.md](add-a-new-business.md). Install or update the
script with:

```bash
cp /root/afro-manager/deploy/new-tenant.sh /root/new-tenant.sh && chmod +x /root/new-tenant.sh
```

## List all businesses

```bash
docker exec $B bash -c 'ls -d sites/*.afromanager.net | sed "s#sites/##"'
```

## Ship a change (logos, colours, app code)

1. Commit and push to GitHub.
2. Build the image on the server:

   ```bash
   bash /root/afro-manager/deploy/build-on-server.sh
   ```

3. In Coolify, click **Redeploy** on the Afro Manager resource.
4. Apply it to every business (take a backup first, see below):

   ```bash
   docker exec $B bench --site all migrate
   ```

GitHub Actions can build the image instead (`.github/workflows/build-image.yml`,
publishing `ghcr.io/tagasimon/afromanager`) once the GitHub account's billing
is in order. Then set the Coolify variables to
`ghcr.io/tagasimon/afromanager`, `latest` and `always`.

## Upgrade ERPNext

1. Change the version in [`erp/Dockerfile`](../erp/Dockerfile) (`BASE_IMAGE`)
   and in `.github/workflows/build-image.yml` (`ERPNEXT_VERSION`).
2. Back up every business, then follow **Ship a change** above.

## Back up

One business, including uploaded files:

```bash
docker exec $B bench --site kazinga-lodge.afromanager.net backup --with-files
```

Every business:

```bash
docker exec $B bench --site all backup --with-files
```

Backups are saved inside the sites volume at
`sites/<business>/private/backups/`. Copy them off the server regularly;
an automated off-server backup is still to be set up.

## Reset a password

Administrator of one business:

```bash
docker exec $B bench --site kazinga-lodge.afromanager.net set-admin-password 'New-Strong-Password'
```

Any user of one business:

```bash
docker exec $B bench --site kazinga-lodge.afromanager.net set-password user@example.com 'New-Strong-Password'
```

## Brand a business that shows the ERPNext logo

Businesses created by `new-tenant.sh` are branded automatically. For one
created any other way:

```bash
docker exec $B bench --site kazinga-lodge.afromanager.net install-app afromanager
```

Check every business at once (installs where missing):

```bash
docker exec $B bash -c 'for d in sites/*.afromanager.net; do s=${d#sites/}; if bench --site $s list-apps 2>/dev/null | grep -q afromanager; then echo "$s: already branded"; else bench --site $s install-app afromanager; fi; done'
```

## Remove a business

Permanent for the business's users: they lose access immediately. ERPNext
takes a final backup and moves the files to `archived_sites`, but treat it
as irreversible and take your own backup first.

```bash
docker exec $B bench --site kazinga-lodge.afromanager.net backup --with-files
docker exec $B bash -c 'bench drop-site kazinga-lodge.afromanager.net --db-root-password "$DB_ROOT_PASSWORD"'
```
