import imaplib
import email
from email.header import decode_header
import json
import os

# Load credentials from .env
env_path = os.path.expanduser("~/.openclaw/workspace/.env")
if os.path.exists(env_path):
    with open(env_path, "r") as f:
        for line in f:
            if "=" in line:
                key, val = line.strip().split("=", 1)
                os.environ[key] = val.strip('"\'')

USERNAME = os.environ.get("TADAAA_EMAIL_USER")
PASSWORD = os.environ.get("TADAAA_EMAIL_PASS")
IMAP_SERVER = os.environ.get("TADAAA_IMAP_SERVER")

MEMORY_FILE = os.path.expanduser("~/.openclaw/workspace/memory/invoices_seen.json")
TEMP_DIR = os.path.expanduser("~/.openclaw/workspace/temp_invoices")

os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

try:
    with open(MEMORY_FILE, 'r') as f:
        seen = json.load(f)
except FileNotFoundError:
    seen = []

try:
    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(USERNAME, PASSWORD)
    mail.select("inbox")
    
    status, messages = mail.search(None, "ALL")
    email_ids = messages[0].split()
    
    new_invoices = []
    
    for email_id in email_ids:
        eid = email_id.decode('utf-8')
        if eid in seen:
            continue
            
        res, msg = mail.fetch(email_id, "(RFC822)")
        for response in msg:
            if isinstance(response, tuple):
                msg = email.message_from_bytes(response[1])
                
                for part in msg.walk():
                    if part.get_content_maintype() == 'multipart':
                        continue
                    if part.get('Content-Disposition') is None:
                        continue
                        
                    filename = part.get_filename()
                    if filename:
                        filename = str(decode_header(filename)[0][0])
                        ext = os.path.splitext(filename)[1].lower()
                        if ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.pdf']:
                            filepath = os.path.join(TEMP_DIR, f"{eid}_{filename}")
                            with open(filepath, "wb") as f:
                                f.write(part.get_payload(decode=True))
                            new_invoices.append(filepath)
                            
        seen.append(eid)
        
    with open(MEMORY_FILE, 'w') as f:
        json.dump(seen, f)
        
    print(json.dumps({"status": "success", "downloaded": new_invoices}))
    
except Exception as e:
    print(json.dumps({"status": "error", "message": str(e)}))
