---
name: manage-products
description: Extract product information from online store links (like Amazon) and create products via the manage-product MCP. Use when the user provides a product link and asks to add or manage it.
---

# Manage Products

This skill handles the extraction of product information from e-commerce websites and creation of those products in the system using the `manage-product` MCP.

## Workflow

1.  **Extract Information**: 
    - When the user provides a product link, use the `browser` tool (or `web_fetch`) to visit the URL.
    - Extract the following details:
        - Name / Title
        - Description
        - Price (Always extract the price including VAT. E.g., if a site shows "£6.52 (7.83 incl. VAT)", use 7.83)
        - Image URLs
    - **Naming Guidelines**:
        - Make the product name simple, readable, and adapted for a British audience. NEVER use ALL CAPS.
        - Product names must describe *exactly* what the product is. Remove brand fluff, slogans, or prefixes (e.g., "Ready to Go", "PARTY GO"). Just write what is shown, for example: "Rose Gold Cups".
        - Remove promotional fluff and subjective adjectives ("amazing", "stunning", "best", etc.).
        - If the product includes a quantity:
            - **`name` (Main Name)**: Do not use brackets. The number should be a natural part of the name, followed by a short word like "pcs" (e.g., "Gold Napkins 20 pcs").
            - **`short_name`**: Format as "[Product] x[Quantity]" (e.g., "Gold Napkins x20").
    - **Description Guidelines (`about`)**:
        - If there are numbers or dimensions, write them clearly and make them part of the sentence. Do not glue them together into a chaotic block (e.g., use "9 inches", not "9''").
        - Take the original description but make it shorter. Rephrase it into a new, easy-to-read paragraph without losing the meaning.
        - Keep it concrete. Remove vague abstractions and focus on factual details.
    - *Note: Try to fetch a supplier image (only one for now) and download it.*
2.  **Create Product**:
    - Use the `manage-product` MCP to create the product with the gathered details.
    - *Note: The external URL of the product should be saved to the `supplier_link` property.*
    - *Note: The supplier's price from the website should be saved to BOTH the `price` and `cost` properties (in £).*
    - If the tool is natively available, call it directly. Otherwise, use the `mcporter` skill/CLI to call the `manage-product` server/tool.
    - After creation, upload the downloaded supplier image using the `tadaaa.upload_product_media` tool with `media_type=supplier_image`.
3.  **Confirm**:
    - Report back to the user with the created product details and confirmation of success.
    - Provide a link to the product using the format `https://tadaaa.uk.com/products/:slug` (where `:slug` is the slug from the created product response).

## Cached Data

### Suppliers
* 16: **Amazon** (Popular)
* 20: **Jelena's Cake** (Popular)
* 3: **Geamos Restaurant** (Popular)
* 19: Allens Hire
* 13: Babushkadeli
* 17: BigMumSamosas
* 6: Brakes
* 7: Cutter&Squidge
* 15: HillsProspect
* 18: lolas.co.uk
* 14: Miranda’s Cakes
* 10: Monmore
* 8: NutsinBulk
* 11: Paul Rhodes
* 5: Soho Sandwich
* 4: TADAAA! Hackney Wick
* 12: TADAAA! Tableware
* 9: VegExpress
* 1: Zemallow
* 2: Zemallow Pies

### Subcategories
* 167: Croissants (Food & Drinks > Breakfast > Croissants)
* 6: Sandwiches (Food & Drinks > Breakfast > Sandwiches)
* 168: Fresh & Light (Food & Drinks > Breakfast > Fresh & Light)
* 134: Charcuterie (Food & Drinks > Appetizers > Charcuterie)
* 135: Cheese Selection (Food & Drinks > Appetizers > Cheese Selection)
* 136: Veggie Selection (Food & Drinks > Appetizers > Veggie Selection)
* 138: Pies & Pastries (Food & Drinks > Appetizers > Pies & Pastries)
* 137: Fruit Selection (Food & Drinks > Appetizers > Fruit Selection)
* 1: Canapés (Food & Drinks > Canapés & Bites > Canapés)
* 33: Tartines (Food & Drinks > Canapés & Bites > Tartines)
* 53: Bruschetta (Food & Drinks > Canapés & Bites > Bruschetta)
* 141: Traditional Georgian Bites (Food & Drinks > Canapés & Bites > Traditional Georgian Bites)
* 146: Meat Salads (Food & Drinks > Salads > Meat Salads)
* 145: Veggie Salads (Food & Drinks > Salads > Veggie Salads)
* 148: Fish Salads (Food & Drinks > Salads > Fish Salads)
* 144: Eastern Classics Salads (Food & Drinks > Salads > Eastern Classics Salads)
* 80: Bread (Food & Drinks > Main Dishes > Bread)
* 158: Meat Mains (Food & Drinks > Main Dishes > Meat Mains)
* 159: Fish Mains (Food & Drinks > Main Dishes > Fish Mains)
* 160: Plant-Based Mains (Food & Drinks > Main Dishes > Plant-Based Mains)
* 161: Bread & Bakery (Food & Drinks > Main Dishes > Bread & Bakery)
* 79: Sauces & Dips (Food & Drinks > Main Dishes > Sauces & Dips)
* 152: Gender Reveal Cakes (Food & Drinks > Cakes > Gender Reveal Cakes)
* 153: Kids’ Birthday Cakes (Food & Drinks > Cakes > Kids’ Birthday Cakes)
* 162: Eastern European Sweets (Food & Drinks > Desserts > Eastern European Sweets)
* 163: Sweet Treats (Food & Drinks > Desserts > Sweet Treats)
* 5: Cupcakes (Food & Drinks > Desserts > Cupcakes)
* 165: Party Lunch Boxes (Food & Drinks > Kids Menu > Party Lunch Boxes)
* 166: Fresh & Healthy (Food & Drinks > Kids Menu > Fresh & Healthy)
* 126: Drinks & Juices (Food & Drinks > Drinks & Juices)
* 127: Tableware (Food & Drinks > Tableware)
* 13: Confetti Cannons (Decor & Mood > Confetti Cannons)
* 171: Dinner Parties (Ready-Made > Celebrations > Dinner Parties)
* 172: Cocktail Parties (Ready-Made > Celebrations > Cocktail Parties)
* 173: Housewarming Party (Ready-Made > Celebrations > Housewarming Party)
* 174: Garden Parties (Ready-Made > Celebrations > Garden Parties)
* 175: Engagement Party (Ready-Made > Celebrations > Engagement Party)
* 176: Anniversary (Ready-Made > Celebrations > Anniversary)
* 181: Table Styling (Ready-Made > Table Styling)
