"""Reassemble the offline game using Python 3."""
import hashlib
import shutil
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / "build"
out.mkdir(exist_ok=True)
version = (root / "VERSION").read_text().strip()
game = out / f"Aetherwild_Pixel_Edition_v{version}.html"

def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(data)
    return checksum.hexdigest()

def assemble(path, prefix, expected):
    temp = path.with_suffix(".tmp")
    with temp.open("wb") as dest:
        for part in sorted((root / "dist").glob(prefix + ".[0-9][0-9]")):
            with part.open("rb") as src:
                shutil.copyfileobj(src, dest)
    if digest(temp) != expected:
        temp.unlink()
        raise ValueError(f"Missing or damaged {prefix} files in dist")
    temp.replace(path)

assemble(game, "game", "c11da08c7344dadbbc67ab2a20eefb27102dc031276f76eb6e68b778331afc1a")
packed = game.with_suffix(".zip")
with zipfile.ZipFile(packed, "w", zipfile.ZIP_DEFLATED) as archive:
    archive.write(game, game.name)
with (out / "SHA256SUMS.txt").open("w", encoding="ascii", newline="\n") as sums:
    for path in [game, packed]:
        print(digest(path), path.name, sep="  ", file=sums)
print(f"Open {game} in your browser.")
