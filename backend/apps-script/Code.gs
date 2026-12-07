/**
 * 3dot14 website lead endpoint (free: Google Apps Script + Google Sheets + Gmail).
 *
 * What it does with each form submission:
 *   1. Validates the fields and drops spam (honeypot, rate limit, size limits).
 *   2. Appends a row to the "Leads" sheet of the spreadsheet this script is bound to.
 *   3. Emails the lead to the inbox for its region (Script Properties), else NOTIFY_DEFAULT.
 *   4. Returns JSON {ok:true} so the website can show a real confirmation.
 *
 * Setup: see backend/README.md. No secrets live in this file; inboxes are set as
 * Script Properties (Project Settings → Script properties):
 *   NOTIFY_DEFAULT  required, e.g. the sales inbox
 *   NOTIFY_INDIA, NOTIFY_SEA, NOTIFY_MENA, NOTIFY_LATAM   optional per-region inboxes
 *   ALLOWED_ORIGIN  optional, e.g. https://3dot14.co (informational; Apps Script can't enforce CORS)
 */

const SHEET_NAME = 'Leads';
const COLUMNS = [
  'receivedAt', 'name', 'email', 'freeEmail', 'company', 'app', 'region', 'type', 'budget', 'goal', 'message',
  'page', 'landing', 'referrer', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content',
  'gclid', 'fbclid', 'li_fat_id', 'consent', 'status', 'owner', 'notes',
];
const REGION_KEY = {
  'India': 'NOTIFY_INDIA',
  'Southeast Asia': 'NOTIFY_SEA',
  'Middle East and North Africa': 'NOTIFY_MENA',
  'Latin America': 'NOTIFY_LATAM',
};
const LIMITS = { name: 120, email: 160, company: 160, app: 300, message: 2000, default: 300 };

function doPost(e) {
  try {
    const raw = (e && e.postData && e.postData.contents) || '';
    if (raw.length > 20000) return json_({ ok: false, error: 'too-large' });
    const d = JSON.parse(raw || '{}');

    if (d.website) return json_({ ok: true }); // honeypot: pretend success to bots
    const email = clean_(d.email, LIMITS.email);
    const name = clean_(d.name, LIMITS.name);
    if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json_({ ok: false, error: 'invalid' });
    if (!d.consent) return json_({ ok: false, error: 'consent-required' });
    if (rateLimited_(email)) return json_({ ok: false, error: 'rate-limited' });

    const row = {};
    COLUMNS.forEach(function (c) { row[c] = clean_(d[c], LIMITS[c] || LIMITS.default); });
    row.name = name; row.email = email;
    row.receivedAt = new Date();
    row.consent = 'yes';
    row.status = 'New';

    const sheet = sheet_();
    sheet.appendRow(COLUMNS.map(function (c) { return row[c]; }));
    notify_(row);
    return json_({ ok: true });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, error: 'server' });
  }
}

// Health check: open the web-app URL in a browser to confirm it's deployed.
function doGet() { return json_({ ok: true, service: '3dot14-leads' }); }

function sheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(SHEET_NAME);
  if (!sh) {
    sh = ss.insertSheet(SHEET_NAME);
    sh.appendRow(COLUMNS);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, COLUMNS.length).setFontWeight('bold');
  }
  return sh;
}

function notify_(r) {
  const props = PropertiesService.getScriptProperties();
  const to = props.getProperty(REGION_KEY[r.region] || '') || props.getProperty('NOTIFY_DEFAULT');
  if (!to) return;
  const subject = 'New website lead: ' + r.name + (r.company ? ' (' + r.company + ')' : '') + ' · ' + (r.region || 'no region');
  const lines = [
    'Name: ' + r.name, 'Email: ' + r.email + (r.freeEmail === 'yes' ? '  (personal email)' : ''),
    'Company: ' + r.company, 'App: ' + r.app, 'Region: ' + r.region, 'Type: ' + r.type,
    'Budget: ' + r.budget, 'Goal: ' + r.goal, '', 'Message:', r.message || '-', '',
    'Page: ' + r.page, 'Landing: ' + r.landing, 'Referrer: ' + r.referrer,
    'UTM: ' + [r.utm_source, r.utm_medium, r.utm_campaign].filter(String).join(' / '),
  ];
  MailApp.sendEmail({ to: to, subject: subject, body: lines.join('\n'), replyTo: r.email });
}

function rateLimited_(email) {
  // max 3 submissions per email per 10 minutes
  const cache = CacheService.getScriptCache();
  const key = 'rl_' + Utilities.base64EncodeWebSafe(email.toLowerCase()).slice(0, 200);
  const n = Number(cache.get(key) || 0);
  if (n >= 3) return true;
  cache.put(key, String(n + 1), 600);
  return false;
}

function clean_(v, max) {
  if (v === undefined || v === null) return '';
  let s = String(v).replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, max);
  // stop spreadsheet formula injection
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s;
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
