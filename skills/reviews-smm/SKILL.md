---
name: reviews-smm
description: "Download a review via tadaaa MCP and render it into a video using Remotion for social networks."
---

# Reviews SMM

This skill describes how to turn a review into a video using Remotion.

## Flow

1. Fetch the review data from the backend using MCP:
   `mcporter call tadaaa.get_review id:<REVIEW_ID>`
2. Save the output directly to a temporary JSON file (e.g., `/openclaw/remotion/props-<REVIEW_ID>.json`).
3. Run Remotion to render the video from the `ReviewVideo` composition:
   ```bash
   cd /root/remotion
   npx remotion render ReviewVideo out/review-<REVIEW_ID>.mp4 --props=props-<REVIEW_ID>.json
   ```
4. Send the resulting video to the user.
