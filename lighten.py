#!/usr/bin/env python3
import argparse
import pathlib
import shutil
import zipfile
import json
import os

p = argparse.ArgumentParser(description="Trim an existing Apocalypssia 5.39 export; no downloads.")
p.add_argument("archive", type=pathlib.Path)
a = p.parse_args().archive.resolve()
out = a.with_name(a.stem + "-Light.zip")
part = out.with_suffix(".zip.partial")
if out.exists() or part.exists():
    p.error("Output already exists; choose a fresh destination.")
removed = []
kept = {}
with zipfile.ZipFile(a) as src:
    m = json.loads(src.read("manifest.json"))
    if m.get("name") != "Apocalypssia" or m.get("version") != "5.39" or len(m.get("files", [])) != 274:
        p.error("Expected the original Apocalypssia 5.39 export.")
    targets = {"overrides/config/fancymenu/assets/background.mp4"}
    for i in src.infolist():
        if i.filename.startswith("overrides/config/QuantifiedAPI/cache/"):
            targets.add(i.filename)
    if not targets.intersection(src.namelist()):
        p.error("No trimmable files found.")
    with zipfile.ZipFile(part, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=1) as dst:
        for i in src.infolist():
            if i.filename in targets:
                removed.append(i.filename)
                continue
            if i.filename in kept:
                raise ValueError("Duplicate entry: " + i.filename)
            kept[i.filename] = (i.CRC, i.file_size)
            with src.open(i) as r, dst.open(i, "w") as w:
                shutil.copyfileobj(r, w, 1024 * 1024)
        dst.comment = src.comment
with zipfile.ZipFile(part) as dst:
    if {i.filename: (i.CRC, i.file_size) for i in dst.infolist()} != kept or dst.testzip() is not None:
        raise ValueError("Integrity verification failed; original untouched.")
if part.stat().st_size >= 1_000_000_000:
    raise ValueError("Result is not below 1 GB; original untouched.")
os.rename(part, out)
print(f"Created {out.name}: {out.stat().st_size:,} bytes. Retained {len(kept)} entries; removed {len(removed)}.")
