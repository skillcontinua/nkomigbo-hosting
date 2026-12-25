import argparse
import hashlib
import json
import pathlib
import shutil
import unicodedata

MEDIA_ROOT = pathlib.Path(r"media\images")
STATIC_SUBJECTS = pathlib.Path(r"static\subjects")
MANIFEST_OUT = pathlib.Path(r"subjects\_manifests\media_folders_manifest.json")
EXTS = {".png", ".jpg", ".jpeg", ".jfif", ".webp", ".svg", ".gif", ".avif"}

def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s).strip()

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="Copy files into static/subjects/<folder>")
    ap.add_argument("--include-persn", action="store_true", help="Also mirror raw persn folder")
    args = ap.parse_args()

    if not MEDIA_ROOT.exists():
        raise SystemExit(f"Missing {MEDIA_ROOT}")

    folders = sorted({p.parent for p in MEDIA_ROOT.rglob("*") if p.is_file() and p.suffix.lower() in EXTS})
    records = []
    copied = 0

    for folder in folders:
        rel_folder = folder.relative_to(MEDIA_ROOT).as_posix()
        if rel_folder == "persn" and not args.include_persn:
            continue
        for src in sorted(folder.iterdir()):
            if not src.is_file() or src.suffix.lower() not in EXTS:
                continue
            rel = src.relative_to(MEDIA_ROOT).as_posix()
            dest = STATIC_SUBJECTS / pathlib.PurePosixPath(rel)
            sha12 = hashlib.sha256(src.read_bytes()).hexdigest()[:12]
            records.append({
                "rel": nfc(rel),
                "folder": nfc(rel_folder),
                "sha256_12": sha12,
                "staged": dest.exists(),
            })
            if args.apply:
                dest.parent.mkdir(parents=True, exist_ok=True)
                if not dest.exists():
                    shutil.copy2(src, dest)
                    copied += 1
                    records[-1]["staged"] = True

    MANIFEST_OUT.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_OUT.write_text(
        json.dumps({
            "manifest_type": "media_folders_intake",
            "provenance_status": "staged_unverified",
            "entry_count": len(records),
            "entries": records,
        }, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Indexed {len(records)} files | copied={copied} | manifest={MANIFEST_OUT}")

if __name__ == "__main__":
    main()
