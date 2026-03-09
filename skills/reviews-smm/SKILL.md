---
name: reviews-smm
description: "Download a review via tadaaa MCP and render it into a video using Remotion for social networks."
---

# Reviews SMM

This skill describes how to turn a review into a video using Remotion.

## Flow

1. Fetch the review data from the backend using MCP:
   `mcporter call tadaaa.get_review id:<REVIEW_ID>`
2. Save the output directly to a temporary JSON file (e.g., `/home/openclaw/remotion/props-<REVIEW_ID>.json`).
3. Determine today's date (YYYY-MM-DD) and create the output directory:
   ```bash
   OUT_DIR="/home/openclaw/.openclaw/workspace/smm/$(date -u +%Y-%m-%d)"
   mkdir -p "$OUT_DIR"
   ```
4. Run Remotion to render the video. The script reads JSON from `stdin` and writes output to the new directory:
   ```bash
   cd /home/openclaw/remotion
   cat props-<REVIEW_ID>.json | bun run render "$OUT_DIR"
   ```
5. Archive the resulting files (video and preview image) into a `.tar.gz` file within the same output directory:
   ```bash
   cd "$OUT_DIR"
   tar -czf review-<REVIEW_ID>.tar.gz review-<REVIEW_ID>-0.jpg review-<REVIEW_ID>-1.mp4
   ```
6. Send the archive to the user in a single message via the `message` tool using the `path` argument.
