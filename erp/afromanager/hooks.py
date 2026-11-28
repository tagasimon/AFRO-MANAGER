app_name = "afromanager"
app_title = "AfroManager"
app_publisher = "Elastic Technologies Limited"
app_description = "Business management for African businesses"
app_email = "hello@elastictech.biz"
app_license = "mit"

required_apps = ["erpnext"]

# ------------------------------------------------------------------
# Branding
# ------------------------------------------------------------------
# Logos, favicon, loading screen and product name are written into each
# site's Website Settings, Navbar Settings and System Settings. That is
# the only place Frappe v16 reliably reads them from when several apps
# are installed. They are re-applied after install and after every
# migrate, so updates can't undo them.
# (No setup_wizard_complete hook on purpose: in v16 declaring one makes
# the app require its own setup wizard, which would reopen the wizard on
# businesses that have already finished it.)
after_install = "afromanager.branding.apply_branding"
after_migrate = ["afromanager.branding.apply_branding"]

# Renames the "ERPNext" tile on the apps screen and app switcher.
boot_session = "afromanager.branding.boot_session"

# Brand colours: desk (app_include_css) and login/website pages (web_include_css).
app_include_css = ["/assets/afromanager/css/afromanager.css"]
web_include_css = ["/assets/afromanager/css/afromanager.css"]

# Shows the horizontal wordmark on the sign-in page (the app icon is used elsewhere).
web_include_js = ["/assets/afromanager/js/afromanager-web.js"]
