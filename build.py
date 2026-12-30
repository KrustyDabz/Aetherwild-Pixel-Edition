"""Reassemble the offline game and optional sprite pack using Python 3."""
import hashlib
import shutil
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / "build"
out.mkdir(exist_ok=True)
version = (root / "VERSION").read_text().strip()
game = out / f"Aetherwild_Prism_v{version}.html"
sprites = out / f"Aetherwild_Sprites_v{version}.zip"
preview = out / f"Aetherwild_Follower_Views_v{version}.png"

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

assemble(game, "game", "a514a1ba676e3732545c3ea172e7ad041616b107261d2f64c7d4d6dfa3fd7f93")
assemble(sprites, "sprites", "722ce51498273a118bd8820d2e1f02b6b321f9bf3735399db6176a7f497d949c")
shutil.copyfile(root / "preview.png", preview)
with zipfile.ZipFile(sprites) as archive:
    if archive.testzip() or sum(n.endswith(".png") for n in archive.namelist()) != 402:
        raise ValueError("Invalid sprite library")
packed = game.with_suffix(".zip")
with zipfile.ZipFile(packed, "w", zipfile.ZIP_DEFLATED) as archive:
    archive.write(game, game.name)
with (out / "SHA256SUMS.txt").open("w", encoding="ascii") as sums:
    for path in [game, packed, sprites, preview]:
        print(digest(path), path.name, sep="  ", file=sums)
print(f"Open {game} in your browser.")
