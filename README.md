# Afro Manager

Afro Manager branding for ERPNext v16, plus the files to build and deploy it.
Every business on afromanager.net runs this app on top of ERPNext.
Brand guide and original artwork: `branding/`.

## What it changes on each business

| Where | What customers see |
|---|---|
| Sign-in page | Horizontal AFRO MANAGER wordmark, charcoal Continue button |
| Top-left of the app, apps screen | App icon; the "ERPNext" tile is renamed Afro Manager |
| Browser tab | "Afro Manager" and the 32px favicon |
| Loading screen | App icon |
| Buttons | Save, Submit, New... in charcoal `#262626` |
| Active navigation | Current module and page in green `#0F6E56` |
| Onboarding / sidebar | "ERPNext" wording replaced with Afro Manager |
| Help menu | Frappe/ERPNext links hidden; "Help & Support" added |
| Emails | App icon; "Sent via ERPNext" footer removed |

Branding is re-applied on install and after every `migrate`, so ERPNext
updates can't undo it.

## Change the look

| To change | Edit |
|---|---|
| App icon | `afromanager/public/images/icon.png` (512×512, transparent) |
| Sign-in wordmark | `afromanager/public/images/logo.png` (keep this file name) |
| Browser tab icon | `afromanager/public/images/favicon.png` (32×32) |
| Brand colours | the hex values at the top of `afromanager/public/css/afromanager.css` |
| Help & Support link | `SUPPORT_URL` in `afromanager/branding.py` |
| Product name | `APP_NAME` in `afromanager/branding.py` |

An `.svg` with the same name takes priority over the `.png`.

Push to `main`, build the image (on the server, or by GitHub Actions),
redeploy in Coolify, then run the migrate command below so existing
businesses pick up the change.

## Repository layout

```
afromanager/                 the Frappe app (hooks, branding, images, CSS)
branding/                    brand guide and original artwork (not built into the image)
Dockerfile                   official ERPNext image + this app
.github/workflows/           builds ghcr.io/<account>/afromanager on every push to main
deploy/docker-compose.yml    paste into Coolify (Docker Compose Empty)
deploy/new-tenant.sh         adds a business:  ./new-tenant.sh kazinga-lodge
deploy/build-on-server.sh    builds the image on the server from this repo
```

## Building the image

Two ways; pick one with Coolify's environment variables (see the top of
`deploy/docker-compose.yml`).

- **On the server** (works without GitHub Actions):
  `bash /root/afro-manager/deploy/build-on-server.sh`, then Redeploy in Coolify.
  Coolify: `FRAPPE_IMAGE=afromanager`, `FRAPPE_VERSION=local`, `FRAPPE_PULL_POLICY=never`.
- **GitHub Actions**: every push to `main` publishes `ghcr.io/tagasimon/afromanager`.
  Coolify: `FRAPPE_IMAGE=ghcr.io/tagasimon/afromanager`, `FRAPPE_VERSION=latest`,
  `FRAPPE_PULL_POLICY=always`.

## Server commands

Install or update the add-a-business script:

```bash
cp /root/afro-manager/deploy/new-tenant.sh /root/new-tenant.sh && chmod +x /root/new-tenant.sh
```

Find the backend container:

```bash
B=$(docker ps --filter label=com.docker.compose.service=backend --format '{{.Names}} {{.Image}}' | awk '$2 ~ /afromanager/ {print $1; exit}')
```

Brand a business created before the app existed (once per business):

```bash
docker exec $B bench --site demo.afromanager.net install-app afromanager
```

Apply new logos/colours or an ERPNext upgrade to every business (take a
backup first):

```bash
docker exec $B bench --site all migrate
```

## Upgrading ERPNext

Change `ERPNEXT_VERSION` in `.github/workflows/build-image.yml` and
`BASE_IMAGE` in `Dockerfile`, push, build, redeploy in Coolify, then run
the migrate command above (after a backup).
