#!/usr/bin/env python3
"""Updates html/images/*.png from the PBIcons repository (source of images/icons).

Each entry is resized per its "resize" geometry (ImageMagick -resize argument,
e.g. "128x128>" to fit within a 128x128 box, "128x>" for a 128px width only),
or copied as-is when "resize" is None.

Sources are downloaded from GitHub by default; with --local DIR they are read
from a local PBIcons working copy instead (e.g. to use files not pushed yet).

The SHA-256 hash of each source is kept in
html/images/<file>.sha256 (version-controlled): if the hash hasn't changed
since the last run, the destination file is left untouched.
"""

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

REPO = "ppoilbarbe/PBIcons"
BRANCH = os.environ.get("PBICONS_BRANCH", "main")
# The repository stores its images via Git LFS: raw.githubusercontent.com only
# returns the LFS pointer, media.githubusercontent.com must be used instead.
# Files are fetched by commit SHA rather than branch name: the CDN caches
# branch URLs (including 404s for freshly pushed files) for several minutes.
MEDIA_BASE = f"https://media.githubusercontent.com/media/{REPO}"
LFS_POINTER_HEADER = b"version https://git-lfs.github.com/spec/"

SCRIPT_DIR = Path(__file__).resolve().parent
DEST_DIR = SCRIPT_DIR.parent / "html" / "images"

# Output quality (convert -quality), used only when the destination extension
# differs from the source one, i.e. when the image is converted to another format.
Q90 = 90

# Destination filename -> source path in PBIcons + resize geometry (None = as-is)
# + output quality for a format conversion.
ICONS = {
    "banner-links.webp":           {"src": "cardolan/banner-links.png",             "resize": None,       "quality": Q90},
    "banner-mahjong.webp":         {"src": "cardolan/banner-mahjong.png",           "resize": None,       "quality": Q90},
    "banner-programs.webp":        {"src": "cardolan/banner-programs.png",          "resize": None,       "quality": Q90},
    "btn-cocktails.png":           {"src": "cardolan/btn-cocktails.png",            "resize": "128x128>", "quality": Q90},
    "btn-links.png":               {"src": "cardolan/btn-links.png",                "resize": "128x128>", "quality": Q90},
    "btn-mahjong.png":             {"src": "cardolan/btn-mahjong.png",              "resize": "128x128>", "quality": Q90},
    "btn-programs.png":            {"src": "cardolan/btn-programs.png",             "resize": "128x128>", "quality": Q90},
    "btn-recipes.png":             {"src": "cardolan/btn-recipes.png",              "resize": "128x128>", "quality": Q90},
    "home-hobbit.png":             {"src": "cardolan/hobbit-home-button-big.png",   "resize": "128x>",    "quality": Q90},
    "pbcardolan-full.png":         {"src": "cardolan/cardolan.png",                 "resize": None,       "quality": Q90},
    "pbcardolan.png":              {"src": "cardolan/cardolan.png",                 "resize": "128x128>", "quality": Q90},
    "pbicons.png":                 {"src": "programs/pbicons.png",                  "resize": "128x128>", "quality": Q90},
    "pbill.png":                   {"src": "programs/pbill-android.png",            "resize": "128x128>", "quality": Q90},
    "pbkdenlivetools.png":         {"src": "programs/pbkdenlivetools.png",          "resize": "128x128>", "quality": Q90},
    "pbkittyconfigstudio.png":     {"src": "programs/pbkittyconfigstudio-full.png", "resize": "128x128>", "quality": Q90},
    "pbnightingale.png":           {"src": "programs/pbnightingale.png",            "resize": "128x128>", "quality": Q90},
    "pbprompt.png":                {"src": "programs/pbprompt-full.png",            "resize": "128x128>", "quality": Q90},
    "pbrecipe.png":                {"src": "programs/pbrecipe-128x128.png",         "resize": "128x128>", "quality": Q90},
    "pbregisteractivity.png":      {"src": "programs/pbregisteractivity.png",       "resize": "128x128>", "quality": Q90},
    "pbrenamer.png":               {"src": "programs/pbrenamer.png",                "resize": "128x128>", "quality": Q90},
    "pi.png":                      {"src": "cardolan/pi-small.png",                 "resize": None,       "quality": Q90},
    "praetorians-background.jpg":  {"src": "cardolan/praetorians-background.jpg",   "resize": None,       "quality": Q90},
    "praetorians-watcher.png":     {"src": "programs/pbregisteractivity.png",       "resize": "512x512>", "quality": Q90},
    "Sindarin.jpg":                {"src": "cardolan/Sindarin-21x9.jpg",            "resize": None,       "quality": Q90},
    "the-one-disk.png":            {"src": "cardolan/the-one-disk.png",             "resize": None,       "quality": Q90},
}


def check_dependencies():
    if shutil.which("convert") is None:
        print("Error: 'convert' (ImageMagick) is required but was not found in PATH.", file=sys.stderr)
        sys.exit(1)


def resolve_commit():
    """Returns the SHA of the PBIcons commit BRANCH currently points to."""
    out = subprocess.run(
        ["git", "ls-remote", f"https://github.com/{REPO}.git", f"refs/heads/{BRANCH}"],
        check=True, capture_output=True, text=True,
    ).stdout.split()
    if not out:
        print(f"Error: branch '{BRANCH}' not found in {REPO}.", file=sys.stderr)
        sys.exit(1)
    return out[0]


def sha256sum(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_args():
    parser = argparse.ArgumentParser(description="Updates html/images from the PBIcons repository.")
    parser.add_argument(
        "-l", "--local", metavar="DIR", type=Path,
        help="read sources from this local PBIcons working copy instead of GitHub",
    )
    return parser.parse_args()


def is_lfs_pointer(path):
    """True if the file is a Git LFS pointer rather than the actual content."""
    with open(path, "rb") as f:
        return f.read(len(LFS_POINTER_HEADER)) == LFS_POINTER_HEADER


def fetch_source(src, dest, local_dir, commit):
    """Copies the PBIcons file src to dest, from local_dir or from GitHub at commit."""
    if local_dir is None:
        print(f"Downloading {src}…")
        urllib.request.urlretrieve(f"{MEDIA_BASE}/{commit}/{src}", dest)
        return
    path = local_dir / src
    print(f"Reading {path}…")
    if not path.is_file():
        print(f"Error: {path} not found.", file=sys.stderr)
        sys.exit(1)
    if is_lfs_pointer(path):
        print(f"Error: {path} is a Git LFS pointer; run 'git lfs pull' in {local_dir}.", file=sys.stderr)
        sys.exit(1)
    shutil.copyfile(path, dest)


def main():
    args = parse_args()
    check_dependencies()

    local_dir = args.local
    commit = None
    if local_dir is None:
        commit = resolve_commit()
        print(f"Using {REPO}@{BRANCH} ({commit[:12]})")
    else:
        local_dir = local_dir.expanduser().resolve()
        if not local_dir.is_dir():
            print(f"Error: {local_dir} is not a directory.", file=sys.stderr)
            sys.exit(1)
        print(f"Using local PBIcons copy {local_dir}")
    updated = 0

    with tempfile.TemporaryDirectory() as tmp:
        for dest_name, icon in ICONS.items():
            src = icon["src"]
            resize = icon["resize"]
            tmp_file = Path(tmp) / Path(src).name
            dest_file = DEST_DIR / dest_name
            hash_file = dest_file.with_name(dest_file.name + ".sha256")

            fetch_source(src, tmp_file, local_dir, commit)
            new_hash = sha256sum(tmp_file)

            if hash_file.exists() and hash_file.read_text().strip() == new_hash:
                print(f"  = {dest_file} (unchanged)")
                continue

            converted = Path(src).suffix.lower() != dest_file.suffix.lower()
            if resize or converted:
                cmd = ["convert", str(tmp_file)]
                if resize:
                    cmd += ["-resize", resize]
                if converted:
                    cmd += ["-quality", str(icon["quality"])]
                subprocess.run(cmd + [str(dest_file)], check=True)
            else:
                shutil.copyfile(tmp_file, dest_file)
            hash_file.write_text(new_hash + "\n")
            print(f"  -> {dest_file}")
            updated += 1

    print(f"\n\n{updated} icons updated.")


if __name__ == "__main__":
    main()
