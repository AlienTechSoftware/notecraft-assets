#!/usr/bin/env python3
"""Validate and package the checked-in demo notebook deterministically."""
from __future__ import annotations

import argparse, hashlib, json, os, shutil, tempfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "shared" / "demo-notebook" / "DemoNotebook"
FORMATS = ("html", "cmgfm")

def files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*") if p.is_file())

def validate() -> tuple[list[str], dict[str, int]]:
    trees: dict[str, dict[str, str]] = {}
    counts: dict[str, int] = {}
    for fmt in FORMATS:
        root = DEMO / fmt
        if not root.is_dir(): raise SystemExit(f"missing notebook format: {fmt}")
        entries = files(root)
        counts[fmt] = len(entries)
        trees[fmt] = {p.relative_to(root).as_posix().replace("index.html", "index.PAGE").replace("index.md", "index.PAGE"): hashlib.sha256(p.read_bytes()).hexdigest() for p in entries}
        pages = [p for p in entries if p.name in ("index.html", "index.md")]
        if not pages or not any(p.name == "_node.toml" for p in entries):
            raise SystemExit(f"invalid notebook structure: {fmt}")
        expected = "index.html" if fmt == "html" else "index.md"
        if any(p.name == ("index.md" if fmt == "html" else "index.html") for p in entries):
            raise SystemExit(f"wrong page format in {fmt}")
    if set(trees["html"]) != set(trees["cmgfm"]):
        raise SystemExit("HTML/CMGFM structure mismatch")
    return sorted(p.name for p in (DEMO / "html").iterdir() if p.is_dir()), counts

def zip_tree(src: Path, out: Path) -> str:
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files(src):
            rel = p.relative_to(src).as_posix()
            info = zipfile.ZipInfo(rel, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, p.read_bytes())
    return hashlib.sha256(out.read_bytes()).hexdigest()

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True)
    ap.add_argument("--core-version", required=True)
    ap.add_argument("--source-commit", required=True)
    ap.add_argument("--out", type=Path, default=ROOT / "dist")
    args = ap.parse_args()
    languages, counts = validate()
    with tempfile.TemporaryDirectory() as td:
        all_root = Path(td) / "notebooks"
        for fmt in FORMATS: shutil.copytree(DEMO / fmt, all_root / fmt)
        args.out.mkdir(parents=True, exist_ok=True)
        hashes = {}
        for fmt in FORMATS:
            name = f"notecraft-demo-{fmt}-v{args.version}.zip"
            hashes[fmt] = {"file": name, "sha256": zip_tree(DEMO / fmt, args.out / name), "size": (args.out / name).stat().st_size}
        name = f"notecraft-demo-all-v{args.version}.zip"
        hashes["all"] = {"file": name, "sha256": zip_tree(all_root, args.out / name), "size": (args.out / name).stat().st_size}
    manifest = {"schema": 1, "name": "notecraft-assets", "version": args.version, "compatibility": {"core": args.core_version}, "source_commit": args.source_commit, "artifacts": hashes, "languages": languages, "parity": "passed", "file_counts": counts}
    (args.out / f"notecraft-assets-v{args.version}.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with (args.out / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for item in hashes.values(): f.write(f"{item['sha256']}  {item['file']}\n")
    print(json.dumps(manifest, indent=2, ensure_ascii=False))

if __name__ == "__main__": main()
