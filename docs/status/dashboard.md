# Branch: Dashboard (current state)

Parent: `CLAUDE.md`. Old detail: `history.md` (search "v3" to "v37").

## Now
- Live version: **v38 = artifact version 41** (30 Nov 2026): new **Posting Hub** tab (`viewHub`). One row per piece (posts grouped by `pieceId || scriptId || id`), a box per platform (IG, FB, Threads, YT Short/Video, X): Posted / Ready / Failed / Missing / Auto-copied / Skip. Marks live in db collection `hub` (doc id = piece key, `{marks:{platform: "auto"|"skip"|"asked"}}`). "Prepare" writes a `messages` doc `kind: "hub-prep"` (pieceId, platform, postId) -> sos-inbox makes that platform's version (own caption/title, best time) and puts it in Approve; on finishing, set new post `pieceId` = the piece key. Top strip shows per-platform connection (account + composioAccountId).
- **v40 = artifact version 43** (30 Nov): new reels (last 3 days) get TODAY slots in the queue.
- **v39 = artifact version 42** (30 Nov): Posting Hub **Repost queue**. 72 old IG reels imported to `posts/ig-<mediaId>` (source import, views, 5 with `hubFlag` time-limited = held back). Settings doc `hub/_settings` {plats:[youtube default], rate:{pl:"auto"|"1"|"2"}}. Per-piece marks `<pl>Pin` (Top), `queue` (add back a held one). "Prepare next 3 days" -> message `kind: "hub-queue"` (sos-inbox 1b3). Untested on the real page yet.
- Before: v37 = artifact version 40 (28 Nov 2026). URL in `private/README.md`. Light only. Design signed off; don't redesign unless asked.
- Tabs: Home (Morning brief, Film Today, Growth + Reach signals, Refresh numbers), Plan (Ideas & scripts, calm reader popup), Approve, Calendar (month grid, Swap, Queue), Studio (Prompt Guy prompt only), Accounts (account cards + Learned / Competitors / Schedules / Engine runs).
- Top bar: multi-select account switch (`sos.accts`), Feedback button (`feedback` collection -> `docs/dashboard-feedback.md`).
- Entrance: v36 "pearl bloom" (WAAPI, transform/opacity only). Replay: sidebar "Welcome ↺".
- Desktop app shortcuts "Social OS" use `dashboard/icon/social-os.ico`; a Claude update may reset the icon (set IconLocation again on the two .lnk files).

## Not yet tried by the user on real data
Approve tap in the new popup, calendar Swap, Post-to chips, Refresh numbers (v27/v31 reel watch-time call untested), new entrance on the real app.

## Open
- Plan/Approve cards don't show `suggestedDay` or `scripts.reach` yet.
- Showcase mode keeps a stale account filter from localStorage (minor).
- "Connect" button with Composio link on each account card (offered, not built).
- Full dashboard audit plan: `docs/plans/2026-11-23-dashboard-audit.md` (not run).

## How to work on it (cost rules)
- `dashboard/index.html` is ~300 KB (~75K tokens). **Never read it whole.** Grep for the function/id, then Read only that range (offset + limit ≤ 150 lines).
- Never read the downloaded live copy (`artifact-*.html`) when the local file is current; it is the same file again.
- Preview: wrap the page in a doctype file, serve with Playwright `page.route(url, r => r.fulfill({path}))` (file:// and local servers are blocked). Check at 390 px.
- Screenshots: take at 390 px or clip to the part you changed; don't Read full-page 1440 px shots.
- Start a fresh chat after each finished dashboard version (save this file first).
