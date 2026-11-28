# Afro Manager

Business management software for tourism businesses in Uganda, built on
ERPNext and hosted at `*.afromanager.net`. Each business gets its own
address and database.

## Folders

| Folder | Contents |
|---|---|
| [`branding/`](branding) | Logo, icon, favicon, colours and the brand guide (original artwork) |
| [`docs/`](docs) | How-to guides: [adding a new business](docs/add-a-new-business.md), [server operations](docs/server-operations.md) |
| [`erp/`](erp) | The Afro Manager ERPNext app and the `Dockerfile` for the server image |
| [`deploy/`](deploy) | Coolify compose file and server scripts (`new-tenant.sh`, `build-on-server.sh`) |
| `.github/workflows/` | Optional GitHub Actions image build |

Future parts (for example `mobile/` or a marketing `website/`) get their
own top-level folder.

## Quick links

- Add a business: `cd /root && ./new-tenant.sh kazinga-lodge`, then follow
  [docs/add-a-new-business.md](docs/add-a-new-business.md).
- Ship a change: push, then `bash /root/afro-manager/deploy/build-on-server.sh`,
  Redeploy in Coolify, and migrate (see
  [docs/server-operations.md](docs/server-operations.md)).
