---
name: invoices
description: "Process invoices sent as images. Parse supplier name, date, and total. Save image to invoices/YYYY-MM-DD/{supplier}-{total}.{ext}."
---

# Invoices

When the user sends an image of an invoice (or mentions they are sending one):
1. Use the `image` tool to read and parse the text from the invoice. Extract:
   - Supplier Name
   - Date
   - Total Amount
2. Format the date as `YYYY-MM-DD`.
3. Create the target directory: `mkdir -p ~/.openclaw/workspace/invoices/YYYY-MM-DD/`.
4. Copy the image to the target location: `invoices/YYYY-MM-DD/{supplier}-{total}.{ext}`.
   (Where {ext} is the original extension of the file).
5. Reply to the user confirming the invoice details and the saved path.