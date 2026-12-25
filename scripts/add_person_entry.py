import argparse, datetime as dt, json, pathlib, unicodedata

REG_PATH = pathlib.Path(r"subjects\_manifests\persons_registry.json")

def nfc(v: str) -> str:
    return unicodedata.normalize("NFC", v).strip()

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--lifespan", default="")
    ap.add_argument("--era", default="")
    ap.add_argument("--strand", action="append", default=[])
    ap.add_argument("--lineage-status", default="unverified_claim",
                    choices=["documented_igbo", "diaspora_contested", "unverified_claim"])
    ap.add_argument("--summary", required=True)
    ap.add_argument("--reviewer", default="theo_seed")
    args = ap.parse_args()

    reg = json.loads(REG_PATH.read_text(encoding="utf-8")) if REG_PATH.exists() else {
        "subject_slug": "persons",
        "mode": "append_only_registry",
        "entries": [],
    }
    entries = list(reg.get("entries") or [])
    slug_key = nfc(args.slug).lower()
    if any(nfc(str(e.get("person_slug") or "")).lower() == slug_key for e in entries):
        raise SystemExit(f"SKIP: {slug_key} already exists in persons_registry.json")

    entries.append({
        "person_slug": nfc(args.slug),
        "canonical_name": nfc(args.name),
        "alternate_names": [],
        "lifespan": nfc(args.lifespan),
        "era": nfc(args.era),
        "strands": [nfc(s) for s in args.strand],
        "lineage_status": args.lineage_status,
        "summary": nfc(args.summary),
        "linked_page_slug": None,
        "archive_refs": [],
        "provenance_status": "seeded_draft",
        "verified_by": args.reviewer,
        "verified_at": dt.date.today().isoformat(),
    })
    reg["entries"] = entries
    reg["entry_count"] = len(entries)
    REG_PATH.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Appended {slug_key} (total={len(entries)})")

if __name__ == "__main__":
    main()
