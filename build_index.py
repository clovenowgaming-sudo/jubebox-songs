import json, os, pathlib, re, urllib.parse

MAX_BYTES = 10 * 1024 * 1024
repo = os.environ.get("GITHUB_REPOSITORY", "USERNAME/jubebox-songs")
branch = os.environ.get("GITHUB_REF_NAME", "main")
songs = []

for f in sorted(pathlib.Path("songs").glob("*")):
    if f.suffix.lower() != ".mp3":
        continue
    m = re.fullmatch(r"(\d+) - (.+?) - (.+)", f.stem)
    if not m:
        print(f"SKIPPED (bad name): {f.name}")
        continue
    if f.stat().st_size >= MAX_BYTES:
        print(f"SKIPPED (10 MB or larger): {f.name}")
        continue
    songs.append({
        "id": int(m[1]),
        "artist": m[2],
        "name": m[3],
        "url": f"https://raw.githubusercontent.com/{repo}/{branch}/songs/{urllib.parse.quote(f.name)}",
    })

pathlib.Path("index.json").write_text(json.dumps({"songs": songs}, indent=2), encoding="utf-8")
print(f"{len(songs)} song(s) indexed")
