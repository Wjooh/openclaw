# Email Skill

**Skill:** `email`

## Description
This skill enables OpenClaw to connect to any standard mailbox (not restricted to Gmail) via the IMAP protocol, read messages, filter them, and download attachments.

## How it works (Inbox Access)
The scripts for this skill (e.g., written in Python using standard libraries like `imaplib` and `email`) establish a secure SSL connection to the mail server (such as `mail.privateemail.com`). The skill can:
- Authenticate to the mailbox.
- Scan the INBOX (or any other folder).
- Parse headers (sender, subject) and message bodies.
- Extract and save attachments (images, PDFs, etc.).

## Credentials Storage
For security reasons, credentials are **never hardcoded in the skill's code**.
All access details are read from a global `.env` file located in the root of the workspace: `/openclaw/.openclaw/workspace/.env`.

Expected variables:
```env
IMAP_SERVER=mail.privateemail.com
IMAP_USER=norbot@tadaaa.uk.com
IMAP_PASS=your_password
```

## Integration with Invoices Skill
This skill is designed to work in tandem with the `invoices` skill. A typical workflow looks like this:
1. **Email skill** checks the inbox periodically (e.g., scheduled via `cron` or checking on `HEARTBEAT`).
2. It finds a new email with an attachment (a photo of a receipt or a PDF invoice).
3. It downloads the attachment to a temporary folder.
4. It passes the downloaded file path to the **Invoices** skill.
5. The `invoices` skill parses the supplier name, date, and total amount, then renames the file to the format `invoices/YYYY-MM-DD/{supplier}-{total}.{ext}` and saves it to the archive.
6. (Optional) **Email skill** marks the original email as read or moves it to a "Processed" folder to avoid duplicate processing.
