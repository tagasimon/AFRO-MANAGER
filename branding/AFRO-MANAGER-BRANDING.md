# AFRO MANAGER — Branding & deployment handoff

Business management software for tourism businesses in Uganda.

## Assets

- `afromanager-logo.png`: horizontal logo, 1429 × 252 px, transparent RGBA PNG. Use on light backgrounds.
- `afromanager-icon-512.png`: 512 × 512 px RGBA PNG. Use for app icon and loading screen.
- `afromanager-favicon-32.png`: 32 × 32 px PNG, derived from the app icon. Use as a browser favicon; fine pattern details may be less visible at this size.
- `afromanager-brand-colours.css`: CSS custom properties for application styling.

The logos were extracted from the approved original raster artwork, not redrawn. Background removal, cropping and resizing were applied. The original raster has slight colour variation; the exact hex values below are the design targets for software styling.

## Brand palette

| Colour | Hex | Use |
| --- | --- | --- |
| Deep green | `#0F6E56` | Primary brand, active navigation, charts |
| Warm gold | `#E0A526` | Accent, secondary chart series |
| Dark charcoal | `#262626` | Wordmark neutral (recommended), primary buttons, text |
| White | `#FFFFFF` | Light background |
| Soft grey | `#F5F6F7` | UI surfaces and inputs (recommended) |
| Border grey | `#E2E4E7` | Dividers and borders (recommended) |

UI font: Inter, with system sans-serif fallback. Keep the approved wordmark as an image, not retyped text. Preserve its aspect ratio and provide clear space. Use white or a light surface behind the horizontal logo.

## GitHub hosting — proposed, not provisioned

Recommended: a company-controlled GitHub organisation (suggested name: `afromanager`, subject to availability and ownership verification), with a private repository `afro-manager` for the app, and GitHub Container Registry (GHCR) for its container image.

Proposed repository: `https://github.com/<confirmed-org>/afro-manager`
Proposed container: `ghcr.io/<confirmed-org>/afro-manager`
Suggested asset path in the repository: `public/branding/` (adapt to the application framework).

Create or select the organisation at https://github.com/account/organizations/new and create the repository under it. Confirm the actual owner/namespace before publishing. Keep credentials and secrets out of the repository; configure registry access separately. No account, repository or container image has been created or verified as owned by the project.
