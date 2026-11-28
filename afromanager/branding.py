"""AfroManager branding.

Replaces the ERPNext/Frappe name, logos, favicon and loading screen on a site.

To change the artwork, replace the files in afromanager/public/images/:
    icon.png      square app icon: top-left of the app, apps screen, loading screen, emails
    logo.png      horizontal wordmark: sign-in page (swapped in by public/js/afromanager-web.js)
    favicon.png   browser tab icon (falls back to the icon)
An .svg with the same name takes priority over a .png.
"""

import os
import re

import frappe

APP_NAME = "Afro Manager"

# Names to replace with APP_NAME wherever they appear in built-in on-screen text.
# Includes earlier spellings so a rename here also updates businesses already branded.
_OLD_NAMES = ("ERPNext", "AfroManager", "AFRO MANAGER", "Afro Manager")

# Where "Help & Support" in the Help menu sends customers. Change as needed,
# for example to "https://wa.me/2567XXXXXXXX" or "https://afromanager.net/help".
SUPPORT_URL = "mailto:hello@elastictech.biz"
SUPPORT_LABEL = "Help & Support"

_IMAGE_EXTENSIONS = (".svg", ".png", ".ico", ".jpg", ".jpeg", ".webp")

# Built-in records whose on-screen text mentions ERPNext.
_TEXT_FIELDS = {
	"Module Onboarding": ["title", "subtitle", "success_message"],
	"Onboarding Step": ["title", "description"],
	"Workspace": ["label", "title"],
}

# Help-menu links that would send customers to Frappe/ERPNext.
_HIDE_HELP_MARKERS = (
	"erpnext.com",
	"frappe.io",
	"github.com/frappe",
	"show_about",
)


def asset_url(basename: str) -> str | None:
	"""Public URL of afromanager/public/images/<basename>.<ext>, if the file exists."""
	folder = frappe.get_app_path("afromanager", "public", "images")
	for ext in _IMAGE_EXTENSIONS:
		if os.path.exists(os.path.join(folder, basename + ext)):
			return f"/assets/afromanager/images/{basename}{ext}"
	return None


def branding() -> dict:
	icon = asset_url("icon")
	return {
		"app_name": APP_NAME,
		"icon": icon,
		"logo": asset_url("logo") or icon,
		"favicon": asset_url("favicon") or icon,
		# brand guide: the square icon is used for the loading screen
		"splash": asset_url("splash") or icon,
	}


def _set_single(doctype: str, values: dict) -> None:
	"""Set only the fields this Frappe version actually has, skipping empty values."""
	meta = frappe.get_meta(doctype)
	values = {k: v for k, v in values.items() if v is not None and meta.has_field(k)}
	if values:
		frappe.db.set_single_value(doctype, values)


def apply_branding(*args, **kwargs) -> None:
	"""Write AfroManager branding into this site's settings."""
	b = branding()

	_set_single(
		"Website Settings",
		{
			"app_name": b["app_name"],
			"app_logo": b["icon"],
			"favicon": b["favicon"],
			"splash_image": b["splash"],
		},
	)
	_set_single("Navbar Settings", {"app_logo": b["icon"]})
	_set_single(
		"System Settings",
		{
			"app_name": b["app_name"],
			# drops the "Sent via ERPNext" line from outgoing emails
			"disable_standard_email_footer": 1,
		},
	)
	_replace_product_name()
	_brand_help_menu()

	frappe.db.commit()
	frappe.clear_cache()


def _replace_product_name() -> None:
	"""Use APP_NAME instead of ERPNext (or an earlier spelling) in onboarding and sidebar labels."""
	old_names = [n for n in sorted(_OLD_NAMES, key=len, reverse=True) if n != APP_NAME]
	pattern = re.compile("|".join(re.escape(n) for n in old_names))
	for doctype, fields in _TEXT_FIELDS.items():
		if not frappe.db.exists("DocType", doctype):
			continue
		meta = frappe.get_meta(doctype)
		fields = [f for f in fields if meta.has_field(f)]
		if not fields:
			continue
		for row in frappe.get_all(doctype, fields=["name", *fields]):
			updates = {
				f: pattern.sub(APP_NAME, row[f])
				for f in fields
				if isinstance(row.get(f), str) and pattern.search(row[f])
			}
			if updates:
				frappe.db.set_value(doctype, row.name, updates, update_modified=False)


def _brand_help_menu() -> None:
	"""Hide Frappe/ERPNext links in the Help menu and add an AfroManager support link."""
	if not frappe.db.exists("DocType", "Navbar Item"):
		return
	items = frappe.get_all(
		"Navbar Item",
		filters={"parent": "Navbar Settings", "parentfield": "help_dropdown"},
		fields=["name", "item_label", "route", "action", "hidden"],
	)
	for item in items:
		target = f"{item.route or ''} {item.action or ''}"
		if not item.hidden and any(m in target for m in _HIDE_HELP_MARKERS):
			frappe.db.set_value("Navbar Item", item.name, "hidden", 1, update_modified=False)

	support = next((i for i in items if i.item_label == SUPPORT_LABEL), None)
	if support:
		if support.route != SUPPORT_URL or support.hidden:
			frappe.db.set_value(
				"Navbar Item", support.name, {"route": SUPPORT_URL, "hidden": 0}, update_modified=False
			)
	else:
		navbar = frappe.get_single("Navbar Settings")
		navbar.append(
			"help_dropdown",
			{"item_label": SUPPORT_LABEL, "item_type": "Route", "route": SUPPORT_URL, "is_standard": 0},
		)
		navbar.flags.ignore_permissions = True
		navbar.save()


def boot_session(bootinfo) -> None:
	"""Show AfroManager instead of ERPNext on the apps screen and app switcher."""
	b = branding()
	for app in bootinfo.get("app_data") or []:
		if app.get("app_name") == "erpnext":
			app["app_title"] = b["app_name"]
			if b["icon"]:
				app["app_logo_url"] = b["icon"]
	if b["icon"]:
		bootinfo.app_logo_url = b["icon"]
