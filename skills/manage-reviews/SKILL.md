---
name: manage-reviews
description: "Workflows for managing customer reviews. Source: Trustpilot. Destination: Tadaaa website via tadaaa MCP. Use for: (1) Monitoring Trustpilot reviews, (2) Syncing reviews to the website, (3) Publishing hidden reviews, (4) Drafting responses, (5) Rendering for SMM. Constraint: NO IMAGE TOOL FOR REVIEWS."
---

# Manage Reviews

This skill provides procedures for handling customer feedback across Trustpilot and the Tadaaa platform.

## Sources & Tools

- **Trustpilot (Source)**: `https://www.trustpilot.com/review/tadaaa.uk.com`
  - Use `browser` to navigate and parse.
  - Review matching is based on Name, Date, and Text.
- **Website (Destination)**: `mcporter` with `tadaaa` MCP. Constraint: ONLY customer reviews. NEVER publish company responses on the website. Replies are strictly for Trustpilot.
  - Tools: `list_reviews`, `get_review`, `create_review`, `update_review`.

## Workflows

### 1. Monitoring & Parsing (Trustpilot)

When asked about reviews on Trustpilot (or if a response is missing):
1. Navigate to Trustpilot using the `browser` tool.
2. Identify reviews that have no response from the company.
3. Draft a response in the user's voice (Digital Strategist/Альберто).
4. **Note**: Do not attempt to post; only provide the draft to the user.

### 2. Website Management (MCP)

When asked about reviews on the "website":
1. Use `mcporter call tadaaa.list_reviews` to see current entries.
2. Use `mcporter call tadaaa.get_review id:<id>` for details.

### 3. Syncing (Trustpilot to Website)

When asked to "copy latest reviews from trustpilot to the website":
1. Fetch latest reviews from Trustpilot (Browser).
2. Fetch latest reviews from the Website (MCP).
3. **Match**: Compare Name, Date, and Text.
4. **Create/Update**: For missing or incorrect reviews, call `mcporter call tadaaa.create_review` or `tadaaa.update_review`.
   - **Formatting**: Always use actual newlines in the `text` field. Never leave literal `\n` characters in the body, as they won't render correctly on the website.
   - **Source Link**: Always include the original review URL from Trustpilot in the `link` field.
   - **Crucial**: Pass `archived: true` to keep them hidden by default.

### 4. Publishing

When asked to "publish" a review on the website:
1. Identify the review ID via `list_reviews`.
2. Call `mcporter call tadaaa.update_review id:<id> archived: false`.
3. This makes the review visible to the public.

### 5. Working with images and video
User will send review images and video in telegram. Download the media, then do `mcporter call tadaaa.upload_review_photo placement=card` or `mcporter call tadaaa.upload_review_video placement=card` to upload them from the website. 

Note: Don't use the `image` tool to analyze images unless user asks specifically.

### 6. Daily Review Check (Cron / Manual)

This is the standard procedure for processing new feedback, typically run every morning at 09:00 UTC.

**Goal**: Sync new reviews from Trustpilot to the website, draft responses, and prepare for publication.

**Steps**:
1. **Check for new reviews on Trustpilot**:
   - Navigate to `https://www.trustpilot.com/review/tadaaa.uk.com`.
   - Compare with `memory/trustpilot_seen.json`.
2. **Copy to website**:
   - For each new review, call `mcporter call tadaaa.create_review`.
   - **Fields**: Include the original Trustpilot URL in the `link` field.
   - **Crucial**: Set `archived: true` (do not publish yet).
   - **State**: Add the Trustpilot review ID (or a hash of Name+Date+Text) to `memory/trustpilot_seen.json`.
3. **Notify User**:
   - If no new reviews: Message "Евгений, сегодня новых отзывов нет."
   - If reviews found: List them and provide the admin link for each: `https://tadaaa.uk.com/control/reviews/{id}`.
4. **Media Request**:
   - For each new review, ask: "Хотите добавить фото или видео к этому отзыву? Если пришлете их мне, я сразу прикреплю."
5. **Draft Response**:
   - Suggest a professional response for Trustpilot in the user's voice (Digital Strategist/Альберто).
   - Note: "Если одобряете, я опубликую этот ответ на Trustpilot." (Wait for approval before posting).
6. **Publishing Request**:
   - Ask the user for permission to publish the review on the website: "Опубликовать этот отзыв на сайте?"

### 7. Processing Direct Submissions (from Telegram)

When the user manually sends a new review in chat to be published on the website, adhere to the following strict rules:

1. **Translation**: If the provided review text is in Russian, it **must** be translated into English before publishing. Do not translate word-for-word; adapt it naturally for an English-speaking audience while preserving the original meaning and sentiment.
2. **Date Prompting**: If the user did not specify the date of the event, you must **ask them for the date first** before publishing the review to the site.
3. **Default City**: If a city is not explicitly mentioned, use London (`city_id=1`) by default.
4. **Capitalization**: Always ensure that the final published text starts with a capital letter.
5. **Default Rating**: If the user does not specify a star rating, default to 5 stars (`rating=5`).

### 8. Rendering for SMM (Remotion)

When the user asks to render a review for social media or SMM (e.g., "render review 217"):
1. Fetch the review data via `mcporter call tadaaa.get_review id:<id>`.
2. Format the review data into a JSON file for Remotion. Ensure you include the `city_name` (e.g., "London" if `city_id` is 1) and a `slug` (e.g., "customer-name-review"). Note that the `rating` field must be provided (e.g., 5).
   **Required format:**
   ```json
   {
     "name": "Customer Name",
     "text": "Review text...",
     "city_name": "London",
     "rating": 5,
     "slug": "customer-name-review",
     "media": {
       "photos": [{ "url": "https://..." }],
       "videos": [{ "url": "https://..." }]
     }
   }
   ```
3. Save this JSON file in the remotion directory: `~/remotion/<slug>.json`.
4. Run the Remotion rendering script using Bun. The command takes the input JSON file and an output directory. The review might contain multiple media items (e.g., 2 photos and 1 video), and the script will generate a separate file for each (e.g., `<slug>-0.jpg`, `<slug>-1.mp4`).
   ```bash
   cd ~/remotion && ~/.bun/bin/bun run scripts/render-review-media.ts <slug>.json out/<slug>
   ```
5. Check the output directory (`~/remotion/out/<slug>`) using `ls -la`. You will likely see multiple files (e.g., `.jpg` and `.mp4`).
6. **Important**: Before sending the files via the `message` tool, you must copy ALL generated files to the workspace directory (`/home/openclaw/.openclaw/workspace/`) to avoid permission errors.
   ```bash
   cp ~/remotion/out/<slug>/* /home/openclaw/.openclaw/workspace/
   ```
7. Send ALL the copied media files to the user using the `message` tool, calling it once for each file (`action="send"`, `media="/home/openclaw/.openclaw/workspace/file.jpg"`).
8. Clean up the temporary JSON and copied media files using `rm`.

**Source of Truth**: This skill defines the exact sequence for review management. The cron job should simply trigger this logic.
