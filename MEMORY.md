# MEMORY.md - Long-Term Memory

## Project: Review Management (TADAAA!)
- **Branding**: ALWAYS write the project name in all caps with an exclamation mark: TADAAA!
- **Rule**: ONLY publish customer reviews on the website. NEVER publish our responses/replies to them on the website. Replies are exclusively for Trustpilot.
- **Status**: Skill `manage-reviews` documented and ready.
- **Tools**: 
  - Source: Trustpilot (`https://www.trustpilot.com/review/tadaaa.uk.com`)
  - Destination: Website via MCP `tadaaa`.
- **Logic**: 
  - Syncing reviews uses `archived: true` by default.
  - Publishing uses `archived: false`.
  - Cron job (09:00 UTC) monitors Trustpilot and stores seen IDs in `memory/trustpilot_seen.json`.

## Personal Insights (Крабик)
// TODO