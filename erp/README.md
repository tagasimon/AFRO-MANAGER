# Afro Manager ERPNext app

The Frappe app installed on every business, plus the `Dockerfile` that adds
it to the official ERPNext image (v16.61.0). It currently handles branding;
tourism features will be added here.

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
| Colours | the values at the top of `afromanager/public/css/afromanager.css` |
| Help & Support link | `SUPPORT_URL` in `afromanager/branding.py` |
| Product name | `APP_NAME` in `afromanager/branding.py` |

Original artwork and the brand guide are in [`../branding`](../branding).
To ship a change, see [Server operations](../docs/server-operations.md#ship-a-change-logos-colours-app-code).

## Files

```
afromanager/hooks.py           what the app plugs into ERPNext
afromanager/branding.py        writes the branding into each business's settings
afromanager/public/            images, CSS and JS served at /assets/afromanager/
Dockerfile                     official ERPNext image + this app
```
