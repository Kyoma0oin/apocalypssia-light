#!/usr/bin/env python3
"""Disable exact, optional client mods in Apocalypssia 5.39. No downloads."""
import argparse
from pathlib import Path

PARTICULAR = "particular-1.20.1-Forge-1.6.3.jar"
VIDEO = ("watermedia-3.0.4.jar", "watermedia_binaries-3.0.4.jar")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instance", type=Path, help="Game folder containing mods/")
    parser.add_argument("--keep-video", action="store_true", help="Keep optional video support")
    parser.add_argument("--restore", action="store_true", help="Restore the exact disabled JARs")
    parser.add_argument("--dry-run", action="store_true", help="Show changes without moving files")
    args = parser.parse_args()
    root = args.instance.expanduser().resolve()
    mods = root / "mods"
    if not mods.is_dir() or mods.resolve() != mods:
        parser.error("Choose an independent game folder with a real mods/ directory (not a link).")
    if not any(mods.glob("*.jar")):
        parser.error("No installed JARs found. Import the original modpack first.")
    # Keep the backup inside mods, with a suffix Forge does not load.
    names = (PARTICULAR,) + (() if args.keep_video else VIDEO)
    operations = []
    for name in names:
        jar = mods / name
        disabled = mods / (name + ".disabled")
        src, dst = (disabled, jar) if args.restore else (jar, disabled)
        if src.is_symlink() or dst.is_symlink():
            parser.error(f"Refusing a symbolic link: {name}")
        if src.exists() and dst.exists():
            parser.error(f"Both versions exist: {name}; resolve manually.")
        if src.is_file():
            operations.append((src, dst))
        elif dst.is_file():
            print(f"Already {'restored' if args.restore else 'disabled'}: {name}")
        else:
            print(f"Not present, skipped: {name}")
    for src, dst in operations:
        print(f"{src.name} -> {dst.name}")
        if not args.dry_run:
            src.rename(dst)
    print(f"{'Would change' if args.dry_run else 'Changed'} {len(operations)} file(s). No downloads or deletions.")

if __name__ == "__main__":
    main()
