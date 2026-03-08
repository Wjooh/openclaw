---
name: notion_products
description: Access and query the Notion database containing product records synchronized with the production studio. Each record represents a product on the TADAAA! website. Use this skill to track media readiness (e.g., status "Заполнить карточку").
---

# Notion Products (Production Studio Sync)

This skill tracks the progress of media shoots for products. The production studio uploads media to the website admin and updates the Notion database.

## Broader Context
We use a Notion Database together with a production studio. Each record corresponds to a product on the TADAAA! website.
When the production studio has completed shooting the media, they upload the media to the website admin and mark the Notion record as **"Заполнить карточку"**. This status means that the product card needs additional info (price, description, ingredients, allergens, etc.) and then it can be published on the website.

## Database & Authentication
- **Database ID**: `2be875f5-4593-80bf-bc26-c30f1bb8ba9a` (Production Team -> Sets & Bundles)
- **Authentication**: The API token is stored in `~/.openclaw/openclaw.json` under `skills.notion.apiKey`.
- Use the Notion API (`https://api.notion.com/v1/databases/{database_id}/query`).

## Checking Ready Products (Workflow)

To tell what products have been marked as ready by the studio (Status = "Заполнить карточку"), use this query:

```bash
curl -s -X POST 'https://api.notion.com/v1/databases/2be875f5-4593-80bf-bc26-c30f1bb8ba9a/query' \
  -H "Authorization: Bearer $(jq -r '.skills.entries.notion.apiKey' ~/.openclaw/openclaw.json)" \
  -H 'Notion-Version: 2022-06-28' \
  -H 'Content-Type: application/json' \
  -d '{
        "filter": {
          "property": "Status",
          "status": {
            "equals": "Заполнить карточку"
          }
        }
      }' | jq -r '.results[] | "- \(.properties.Name.title[0].plain_text) (\(.url))"'
```

## Cross-Reference: `manage-products`
Products identified here in Notion correspond to products that either exist or need to be managed on the TADAAA! website. 
Once a product is marked as "Заполнить карточку" in Notion (media uploaded), the remaining details (price, description, ingredients, allergens) must be filled before publication. 
To update or create products on the website, refer to the **`manage-products`** skill. That skill uses the `tadaaa` MCP to push updates to the website's catalog. Future workflows will bridge the gap between extracting from Notion and updating via the `tadaaa` MCP.