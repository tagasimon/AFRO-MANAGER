# Adding a new business

Each business gets its own web address (`name.afromanager.net`), its own
database and its own users. No business can see another's data.
Allow about 10 minutes from start to handover.

## Before you start

Collect from the business:

- **Business name**, for example Kazinga Lodge Ltd.
- **Short web name**: lowercase letters, numbers and dashes only, for
  example `kazinga-lodge`. It becomes the address
  `kazinga-lodge.afromanager.net` and is hard to change later. A few names
  such as `mail` and `www` are [reserved](email-setup.md#reserved-names).
- **Owner's name and email**.
- **Currency** (usually UGX) and **financial year**: July–June or
  January–December.
- **Staff who will use the system** and what each one does.

## 1. Create the business (about 2 minutes)

1. In Coolify, open **Servers > localhost > Terminal** and click Connect.
2. Run, using the short web name:

   ```bash
   cd /root && ./new-tenant.sh kazinga-lodge
   ```

3. Wait for `Done.` It prints the address and an **Administrator password**.
   Save the password in the password manager straight away. It is shown
   only once.

The business is branded as Afro Manager automatically. Nothing needs
changing in Coolify, DNS or certificates.

**Check:** open `https://kazinga-lodge.afromanager.net` in a private browser
window. You should see the Afro Manager sign-in page.

## 2. Run the setup wizard (about 5 minutes)

Sign in as `Administrator` with the printed password. The setup wizard
opens. Fill it in for the business:

| Field | Enter |
|---|---|
| Language | English |
| Country | Uganda |
| Time zone | Africa/Kampala |
| Currency | UGX (or the business's currency) |
| Your name, email, password | **The owner's** details and a new password. This becomes the owner's login, with full rights. |
| Company name | The business's registered name |
| Abbreviation | 2–4 letters, e.g. `KL`. Used in account names. |
| Financial year | The business's year, e.g. 1 July – 30 June |
| Chart of accounts | Standard |

The wizard takes a minute or two to finish.

## 3. Add the staff (about 2 minutes each)

1. In the search bar, type **User** and open the Users list.
2. Click **New**, enter the person's email and first name, and save.
3. In **Roles**, tick only what they need:

| Job | Roles |
|---|---|
| Accountant / cashier | Accounts User |
| Sales / front desk / reservations | Sales User |
| Buying from suppliers | Purchase User |
| Store keeper | Stock User |
| Manager who sees everything | Accounts Manager, Sales Manager, Purchase Manager, Stock Manager |
| Owner / admin only | System Manager |

4. **Set their password.** Until email is set up (see
   [email-setup.md](email-setup.md)), the system can't email a welcome
   link, so set a password from the server terminal:

   ```bash
   B=$(docker ps --filter label=com.docker.compose.service=backend --format '{{.Names}} {{.Image}}' | awk '$2 ~ /afromanager/ {print $1; exit}')
   docker exec $B bench --site kazinga-lodge.afromanager.net set-password staff@example.com 'A-Strong-Password'
   ```

   Ask them to change it after their first sign-in (avatar > My Settings >
   Change Password).

## 4. Optional set-up

- **Their logo on invoices and receipts:** search *Letter Head*, create one
  with the business's logo, and tick *Default*. This is separate from the
  Afro Manager branding, which stays.
- **Their own email address** for invoices and replies: see
  [email-setup.md](email-setup.md#layer-2-a-businesss-own-mailbox-optional).
  Without it, email goes out from the platform sender once that is set up.
- **Customers, suppliers and items from Excel:** search *Data Import*.
- **Opening balances:** search *Opening Invoice Creation Tool* and
  *Journal Entry*.

## 5. Hand over to the owner

Send the owner:

- Address: `https://kazinga-lodge.afromanager.net`
- Their sign-in: the email and password from the wizard (step 2)
- How to get help: the **Help & Support** item in the Help menu

Keep the **Administrator** password with Elastic Technologies for support.
Don't give it to the business; the owner's own account already has full
rights.

## Checklist

- [ ] Address opens with the Afro Manager sign-in page
- [ ] Administrator password saved in the password manager
- [ ] Setup wizard finished with the business's details
- [ ] Owner account works
- [ ] Staff accounts created with the right roles
- [ ] Business added to the client list (name, address, date, plan)

## If something goes wrong

| You see | What it means / fix |
|---|---|
| `... already exists. Nothing done.` | That web name is taken. Pick another, or the business was already created. |
| `Invalid name` | Use only lowercase letters, numbers and dashes. |
| `... is reserved` | That name is kept for email or other services. Choose another. |
| `Could not find the running ERPNext backend container` | Afro Manager isn't running. Check the resource in Coolify and redeploy. |
| Browser: "site can't be reached" | Typo in the address, or your device cached an old DNS answer; try a private window. |
| Page says `... does not exist.` | No business with that name. List them with the command in [server-operations.md](server-operations.md#list-all-businesses). |
| ERPNext logo instead of Afro Manager | Branding not installed on that business. See [server-operations.md](server-operations.md#brand-a-business-that-shows-the-erpnext-logo). |
| Administrator password lost | See [server-operations.md](server-operations.md#reset-a-password). |
