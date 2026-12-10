"""Direct YouTube Data API uploader with scheduled publish times (official API, user's own Google project).

Secrets live OUTSIDE the repo: C:\\Users\\gazni\\.social-os\\ (client_secret.json = Desktop-type OAuth client,
token.json = created by `auth`). Nothing here is committed.

Commands:
  python -m tools.sos.yt_upload auth
  python -m tools.sos.yt_upload upload PLAN.json [--limit N] [--yes]     (no --yes = dry run, uploads nothing)

PLAN.json = list of {"file": "C:/.../a.mp4", "title": "...", "description": "...", "tags": ["..."],
                     "publishAt": "2026-12-12T13:30:00Z", "playlist": "<playlist title>" (optional),
                     "lang": "ml" (optional, default ml)}
Each upload is private + status.publishAt (YouTube flips it public by itself). Done files are logged in
LEDGER (same folder) so a re-run never uploads twice. Google limit: 100 uploads/day (own bucket, 1 unit each).
"""
import json
import sys
from pathlib import Path

SECRETS = Path.home() / ".social-os"
CLIENT = SECRETS / "client_secret.json"
TOKEN = SECRETS / "token.json"
LEDGER = SECRETS / "yt_uploaded.json"
SCOPES = ["https://www.googleapis.com/auth/youtube"]


def _creds():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    c = Credentials.from_authorized_user_file(str(TOKEN), SCOPES)
    if not c.valid:
        c.refresh(Request())
        TOKEN.write_text(c.to_json(), encoding="utf-8")
    return c


def auth():
    from google_auth_oauthlib.flow import InstalledAppFlow
    SECRETS.mkdir(exist_ok=True)
    if not CLIENT.exists():
        sys.exit(f"Missing {CLIENT}. Save the Desktop-app OAuth client JSON there first.")
    c = InstalledAppFlow.from_client_secrets_file(str(CLIENT), SCOPES).run_local_server(port=0)
    TOKEN.write_text(c.to_json(), encoding="utf-8")
    print("Saved token:", TOKEN)


def upload(plan_path, limit, go):
    plan = json.loads(Path(plan_path).read_text(encoding="utf-8"))
    done = json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else {}
    todo = [p for p in plan if p["file"] not in done][:limit]
    print(f"{len(todo)} to upload ({len(done)} already done). {'LIVE' if go else 'DRY RUN, nothing sent'}")
    if not go:
        for p in todo:
            print(" -", Path(p["file"]).name, "|", p["title"], "|", p["publishAt"],
                  "| exists" if Path(p["file"]).exists() else "| FILE MISSING")
        return
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    yt = build("youtube", "v3", credentials=_creds())
    lists = {i["snippet"]["title"]: i["id"] for i in
             yt.playlists().list(part="snippet", mine=True, maxResults=50).execute().get("items", [])}
    for p in todo:
        body = {
            "snippet": {"title": p["title"][:100], "description": p["description"],
                        "tags": p.get("tags", []), "categoryId": p.get("categoryId", "28"),
                        "defaultLanguage": p.get("lang", "ml"), "defaultAudioLanguage": p.get("lang", "ml")},
            "status": {"privacyStatus": "private", "publishAt": p["publishAt"],
                       "selfDeclaredMadeForKids": False},
        }
        media = MediaFileUpload(p["file"], mimetype="video/*", resumable=True, chunksize=8 * 1024 * 1024)
        req = yt.videos().insert(part="snippet,status", body=body, media_body=media, notifySubscribers=False)
        resp = None
        while resp is None:
            _, resp = req.next_chunk()
        done[p["file"]] = {"id": resp["id"], "publishAt": p["publishAt"]}
        LEDGER.write_text(json.dumps(done, indent=1), encoding="utf-8")
        print("uploaded", resp["id"], p["title"], "->", p["publishAt"])
        if p.get("playlist") in lists:  # optional: playlist title (made by yt_channel)
            yt.playlistItems().insert(part="snippet", body={"snippet": {
                "playlistId": lists[p["playlist"]], "resourceId": {"kind": "youtube#video", "videoId": resp["id"]}}}).execute()


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["auth"]:
        auth()
    elif a[:1] == ["upload"] and len(a) >= 2:
        lim = int(a[a.index("--limit") + 1]) if "--limit" in a else 100
        upload(a[1], lim, "--yes" in a)
    else:
        print(__doc__)
