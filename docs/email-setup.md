# Email

Afro Manager sends email for password resets, staff welcome links,
notifications, and invoices or quotes that users email to customers.

## How it works: two layers

| Layer | Who sets it up | Sends from | Covers |
|---|---|---|---|
| 1. Platform sender (Resend) | Elastic Technologies, once | `notifications@mail.afromanager.net` | Every business, automatically |
| 2. The business's own mailbox | Per business, optional | the business's address, e.g. `info@kazingalodge.com` | That business only; replies reach them |

For each email, ERPNext uses the business's own **Default Outgoing** Email
Account if it has one. Otherwise it falls back to the platform settings
shared by every business (the bench's `common_site_config.json`).

> **Status:** Layer 1 is planned with [Resend](https://resend.com) and not set
> up yet. Until it is, a business can only send email after adding its own
> mailbox (Layer 2).

## Layer 1: platform sender with Resend (one-time)

### 1. Sending domain

Use the subdomain **`mail.afromanager.net`**, which keeps the platform's
sending reputation separate from the main domain (Resend recommends sending
from a subdomain).

- From address: `notifications@mail.afromanager.net`
- Sender name: `Afro Manager`

`mail` (and the other names listed in [Reserved names](#reserved-names))
can't be used as a business name; `new-tenant.sh` refuses them.

### 2. Verify the domain in Resend

1. Resend > **Domains** > **Add domain** > `mail.afromanager.net`.
2. Copy every record from the domain's **Records** tab into Cloudflare
   (DNS for `afromanager.net`), exactly as shown, with proxy status
   **DNS only** (grey cloud). Typically:
   - a DKIM `TXT` record at `resend._domainkey.mail`
   - SPF records (`MX` and `TXT`) at `send.mail`. Newer Resend domains may
     show `CNAME` records instead; add whatever the Records tab shows.
   In Cloudflare's *Name* field, enter only the part before
   `afromanager.net` (e.g. `send.mail`).
3. Click **Verify** in Resend. It often completes within minutes.
4. Add DMARC in Cloudflare: `TXT` at `_dmarc` with
   `v=DMARC1; p=none;` (start with `p=none` and tighten later).

The existing Namecheap email-forwarding records on `afromanager.net` are
not affected; Resend's records live on the `mail` subdomain.

### 3. Create an API key

Resend > **API Keys** > create `afromanager-erpnext` with **sending**
permission, limited to `mail.afromanager.net` if offered. Save it in the
password manager. It goes only on the server, never into Git.

### 4. Give the settings to every business

In the server terminal (see [server-operations.md](server-operations.md)):

```bash
B=$(docker ps --filter label=com.docker.compose.service=backend --format '{{.Names}} {{.Image}}' | awk '$2 ~ /afromanager/ {print $1; exit}')
docker exec $B bench set-config -g mail_server smtp.resend.com
docker exec $B bench set-config -gp mail_port 587
docker exec $B bench set-config -gp use_tls 1
docker exec $B bench set-config -g mail_login resend
docker exec $B bench set-config -g mail_password 're_PASTE_THE_API_KEY'
docker exec $B bench set-config -g auto_email_id notifications@mail.afromanager.net
docker exec $B bench set-config -g email_sender_name 'Afro Manager'
docker exec $B bench set-config -gp always_use_account_email_id_as_sender 1
```

What these do:

- Port `587` with `use_tls` is STARTTLS; Resend also accepts `465` (then use
  `use_ssl 1` instead of `use_tls 1`).
- `email_sender_name` must be set, or ERPNext names the sender "Frappe".
- `always_use_account_email_id_as_sender` makes every email go out from the
  verified address. Without it, ERPNext would try to send as the staff
  member's own email, which Resend rejects because that domain isn't verified.
  The staff member's name still shows as the sender name.

The settings are stored in the sites volume, so they survive redeploys.
Then click **Restart** on the Afro Manager resource in Coolify so the
background workers pick them up.

### 5. Test

```bash
docker exec $B bench --site demo.afromanager.net execute frappe.sendmail --kwargs '{"recipients": "you@example.com", "subject": "Afro Manager test", "message": "Email from Afro Manager is working.", "now": true}'
```

Check the inbox (and spam folder), and the **Logs** page in Resend.

### Things to watch

- **Shared reputation:** every business sends through one domain. Watch
  bounces and complaints in Resend, and stop a business that sends spam.
- **Replies** to `notifications@` aren't read. Businesses that want replies
  should add their own mailbox (Layer 2).
- **Volume:** check the Resend plan's sending limits as businesses grow.

## Layer 2: a business's own mailbox (optional)

### What the business provides

| Item | Notes |
|---|---|
| An email address they control | Best on their own domain (Google Workspace, Microsoft 365, Zoho or their web host). A Gmail address works for small volumes but has daily sending limits. |
| SMTP server and port | Published by their provider. Gmail and Google Workspace: `smtp.gmail.com`, port `587`. |
| Login and an **app password** | Gmail and Outlook need 2-step verification and an app password; the normal password won't work. |
| SPF/DKIM on their domain | Normally already set up by their email provider. |

### Set it up in their Afro Manager

1. Sign in to their site, search **Email Account**, click **New**.
2. Enter the email address and the app password, and the SMTP server and
   port if they aren't filled in automatically.
3. Tick **Enable Outgoing** and **Default Outgoing**.
4. Optional: tick **Enable Incoming** to bring their emails into the
   system (IMAP details from the same provider).
5. Save. Saving tests the login and shows an error if it fails.

From then on this business sends from its own address, including password
resets; the platform sender is no longer used for it.

### Alternative for later: their domain through Resend

A business with its own domain but no mailbox provider could send through
Afro Manager's Resend account instead: verify their domain in Resend (they
add the DNS records), then create their Email Account with the Resend SMTP
settings above and their own From address. Resend documents this as a
*multi-tenant domain setup*. Not set up yet.

## Reserved names

These can't be business names, because they are used, or may be used, for
email and other services under `afromanager.net`:

`www`, `mail`, `send`, `smtp`, `imap`, `api`, `app`, `admin`, `status`,
`docs`, `help`, `support`, `blog`
