# Lead backend: Google Sheet + email (free)

Website form → Google Apps Script web app → a row in a Google Sheet + an email to the right regional inbox. It's free on any Google account, and there's no server to run.

## Set it up (about 10 minutes)

1. **Create the sheet.** In Google Drive, create a spreadsheet named `3dot14 website leads`.
2. **Add the script.** In the sheet, open **Extensions → Apps Script**. Delete the sample code and paste in everything from `apps-script/Code.gs`. Save.
3. **Set the inboxes.** In Apps Script, open **Project Settings → Script properties** and add:
   | Property | Value |
   |---|---|
   | `NOTIFY_DEFAULT` | the inbox every lead goes to (for example the sales inbox) |
   | `NOTIFY_INDIA`, `NOTIFY_SEA`, `NOTIFY_MENA`, `NOTIFY_LATAM` | optional: territory leads' inboxes |
4. **Deploy.** Click **Deploy → New deployment → Web app**.
   - Execute as: **Me**
   - Who has access: **Anyone**

   Approve the permissions it asks for (Sheets and sending mail). Copy the **Web app URL**. It ends in `/exec`.
5. **Test it.** Open the URL in a browser. You should see `{"ok":true,"service":"3dot14-leads"}`.
6. **Connect the website.** Put the URL in a `.env` file at the project root:
   ```
   PUBLIC_LEAD_ENDPOINT=https://script.google.com/macros/s/XXXX/exec
   ```
   On Cloudflare Pages or Netlify, add the same variable in the site's environment settings, then rebuild.

## What lands in the sheet

One row per lead. Columns:

- **The lead:** name, email (flagged if it's a personal address like Gmail), company, app, region, type, budget, goal and message.
- **Where it came from:** the page, landing page, referrer, UTM tags and ad click IDs.
- **For your team:** `status`, `owner` and `notes`, to fill in as you work the lead.

## Protection built in

- A hidden honeypot field catches bots.
- Each email address is limited to 3 submissions per 10 minutes.
- Fields have size limits, and anything that could run as a spreadsheet formula is neutralised.
- Consent is required; the site sends it only when the visitor ticks the box.
- If the endpoint fails, the website shows an error and the sales email address. It never claims success.

## Moving to a CRM later

When you choose HubSpot, Zoho or Salesforce, add a call in `notify_()` that posts the same `row` to the CRM's form API. The website doesn't change.

## Limits

Apps Script on a free Google account can send about 100 emails a day, which is far above normal lead volume. A Google Workspace account raises that to 1,500.
