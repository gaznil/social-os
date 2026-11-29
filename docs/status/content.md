# Branch: Content in progress (current state)

Parent: `CLAUDE.md`. Old detail: `history.md`.

## This week's calendar (ig-ai-tools, 19:00 daily, set 29 Nov)
- Sun 29: `p1129-sale-mrp` (script `d1129-sale-mrp`, keyword SALE -> Porotta DM automation still to set up; check Amazon app still has the Price History button).
- Mon 30 `c1130-gguf-malware`, Tue 1 `c1201-skill-red-flags`, Wed 2 `c1202-meta-ads`: scripts ready, need filming.
- Thu 3 `c1203-gmail-send-as`, Fri 4 `c1204-claude-excel`, Sat 5 `c1205-marketing-skills`, Sun 6 `c1206-github-alternatives`: status `draft`, **scripts not written yet, write each before its day.**

## Vakkachan reel (resume: "continue social os vakkachan script")
- Script A v2 in `scripts/d1129-vakkachan-clone`; files in `C:\Gaznil\social-os-media\ig-ai-tools\vakkachan\` (`lines.json`, `ref-clean.mp3`, `more\ref-big.wav`).
- Use the user's OWN ElevenLabs voice "vakkachan" (look up id via `GET /v1/voices`, key = `ELEVENLABS_API_KEY`, Starter account). Only Vakkachan's lines (v0, v2, v4) get voiced; never the user's lines (v1, v3).
- Steps: get the user's script notes -> rewrite with `private/knowledge/script-playbook.md` -> user approves -> then voice. Never swap in the real voice to fake the demo.
- Offer open: delete Claude's "Vakkachan clone v2" voice (needs user's yes).

## Script rules in force
- `private/knowledge/script-playbook.md` (Idea Value Matrix, 9 principles, text hooks) + `storytelling-formats.md` (18 formats). RULES.md rule 11 and "Reach design" (no spoken send-asks).
- Carousel design library waits for the user's reference carousels (`C:\Gaznil\social-os-media\carousel-library\from-gaznil\`).
