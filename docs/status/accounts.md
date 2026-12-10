# Branch: Accounts + publishing (current state)

Parent: `CLAUDE.md`. Account details live in `private/accounts/<id>/` only. Old detail: `history.md`.

## Now
- **ig-ai-tools** (Instagram): active, Composio `instagram_molt-inane` ACTIVE. 1 post/day 19:00 set for week of 29 Nov (was 4/week). Pillars incl. #6 "Marketing quick wins" (25%). On camera, Malayalam / Manglish, captions English. Own 50 posts archived (`private/accounts/ig-ai-tools/archive/`, db `archive/ig-ai-tools`) + `reach-baseline.md` (skip rate under 50% = ~14x reach).
- **yt-ai-tools** (YouTube): Composio ACTIVE; user posts Shorts by hand for now. Composio's YouTube Data API quota was exceeded 23 Nov (only Analytics views come through). **30 Nov FIXED: YouTube now runs on the user's own Google Cloud project via a Composio custom auth config. Connection ids + channel are in `private/accounts/yt-ai-tools/CONNECTION.md`; ALWAYS pass that account id in Composio YouTube calls (the old shared one is out of quota). Quota (Google docs, checked 10 Dec 2026): uploads have their OWN bucket, 100/day and 100/min at 1 unit each (the old 1,600-unit rule is gone); other calls share 10,000/day (videos.update 50). So the 72-reel queue can go up in one session. Scheduling = upload private + status.publishAt (ISO time; videos.update must also send privacyStatus private). Composio's two upload tools have no publishAt field: use COMPOSIO_PROXY_EXECUTE (raw API) or the direct-API script `tools/sos/yt_upload.py` (user said YES 10 Dec 2026; auth once with a Desktop-type OAuth client saved in ~/.social-os/client_secret.json; `upload PLAN.json` is a dry run unless --yes, which needs the user's post yes). Posting RATE stays 1-2/day for channel health. Repost queue: 72 IG imports exist, no YouTube versions made yet. Composio's upload tool has no publish-at field: 'schedule' = the daily run posts at plannedAt after the user's yes. Keep the Google consent screen Published (Testing expires tokens after 7 days).**
- LinkedIn: Composio linked, no account set up. Facebook/Threads: PUBLISH.md written, not connected. X: copy + open only (no free API).
- Results: `sos-results` + `results.py scorecard`; not yet run weekly on real numbers.

## Open
- Composio links for Facebook/Threads; "Porotta link" meaning unclear (ask).
- Parked by user: "run everything from the dashboard" (see history.md 1 Nov). Nothing to build until the user says.
