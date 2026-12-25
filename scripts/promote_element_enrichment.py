import argparse
import datetime as dt
import json
import pathlib
import unicodedata

DEFAULT_STAGING = pathlib.Path(r"subjects\_element_enrichment_staging.json")
DEFAULT_TARGET = pathlib.Path(r"subjects\four_day_monograph_enrichment.json")
STATIC_DIR = pathlib.Path(r"static")
DAYS = ("eke", "orie", "afo", "nkwo")


def nfc(value: str) -> str:
    return unicodedata.normalize("NFC", value).strip() if isinstance(value, str) else ""


def media_exists_on_disk(rel_or_posix: str) -> tuple[bool, str]:
    cleaned = nfc(rel_or_posix).lstrip("/")
    candidates = [
        pathlib.Path(cleaned),
        STATIC_DIR / cleaned,
        STATIC_DIR / cleaned.removeprefix("static/"),
    ]
    for p in candidates:
        if p.exists() and p.is_file():
            # Store static-relative path when under static/
            try:
                rel = p.relative_to(STATIC_DIR).as_posix()
                return True, rel
            except ValueError:
                return True, p.as_posix()
    return False, cleaned


def entry_key(item: object, field: str) -> str:
    if isinstance(item, dict):
        return nfc(str(item.get(field) or item.get("name") or item.get("path") or "")).lower()
    return nfc(str(item)).lower()


def merge_list_with_provenance(
    existing: list,
    candidates: list,
    *,
    kind: str,
    key_field: str,
    provenance_tag: dict,
    check_disk: bool = False,
    stats: dict,
) -> list:
    merged = list(existing or [])
    seen = {entry_key(x, key_field) for x in merged if entry_key(x, key_field)}

    for raw in candidates or []:
        if check_disk:
            ok, normalized_path = media_exists_on_disk(str(raw))
            if not ok:
                stats["skipped_missing_media"] += 1
                continue
            label = normalized_path
        else:
            label = nfc(str(raw))
            normalized_path = label

        k = label.lower()
        if not k or k in seen:
            stats["skipped_duplicates"] += 1
            continue

        seen.add(k)
        record = (
            {"path": normalized_path, "type": "image", **provenance_tag}
            if kind == "media"
            else {"name": label, **provenance_tag}
        )
        merged.append(record)
        stats[f"added_{kind}"] += 1

    return merged


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--staging", type=pathlib.Path, default=DEFAULT_STAGING)
    parser.add_argument("--target", type=pathlib.Path, default=DEFAULT_TARGET)
    parser.add_argument("--status", default="staged_unverified", choices=["staged_unverified", "reviewed_draft", "attested"])
    parser.add_argument("--reviewer", default="automated_staging_pass")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    if not args.staging.exists():
        raise SystemExit(f"Staging file not found: {args.staging}")

    staging = json.loads(args.staging.read_text(encoding="utf-8"))
    target = json.loads(args.target.read_text(encoding="utf-8")) if args.target.exists() else {
        "schema_version": "1.0",
        "elements": {},
    }
    target.setdefault("elements", {})

    today = dt.date.today().isoformat()
    source_manifest = nfc(staging.get("source_dir", "I:\\NKOMIGBO_FILES\\ODINALA\\four_day_week"))
    stats = {
        "added_deities": 0,
        "added_symbols": 0,
        "added_media": 0,
        "skipped_duplicates": 0,
        "skipped_missing_media": 0,
    }

    staged_elements = staging.get("elements") or {}
    for day in DAYS:
        src_elem = staged_elements.get(day) or {}
        dst_elem = target["elements"].setdefault(
            day,
            {
                "slug": day,
                "canonical_name": nfc(day.title()),
                "orthography_variants": [],
                "elemental_role": "",
                "provenance_status": args.status,
                "symbols": [],
                "deities": [],
                "media": [],
                "extended_sections": {
                    "market_and_social_function": "",
                    "proverbs_and_maxims": [],
                    "regional_variations": [],
                    "source_extract_ids": [],
                },
            },
        )

        prov = {
            "provenance_status": args.status,
            "source_manifest": source_manifest,
            "verified_by": args.reviewer,
            "verified_at": today,
        }

        dst_elem["deities"] = merge_list_with_provenance(
            dst_elem.get("deities"),
            src_elem.get("candidate_deities"),
            kind="deities",
            key_field="name",
            provenance_tag=prov,
            stats=stats,
        )
        dst_elem["symbols"] = merge_list_with_provenance(
            dst_elem.get("symbols"),
            src_elem.get("candidate_symbols"),
            kind="symbols",
            key_field="name",
            provenance_tag=prov,
            stats=stats,
        )
        dst_elem["media"] = merge_list_with_provenance(
            dst_elem.get("media"),
            src_elem.get("verified_static_media"),
            kind="media",
            key_field="path",
            provenance_tag=prov,
            check_disk=True,
            stats=stats,
        )

        # Keep top-level element status at least as conservative as the staged tag
        if dst_elem.get("provenance_status") in (None, "", "unverified"):
            dst_elem["provenance_status"] = args.status

    print("Promotion summary:", json.dumps(stats, indent=2))
    if not args.apply:
        print("DRY RUN only. Re-run with --apply to write", args.target)
        return

    args.target.write_text(json.dumps(target, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Wrote", args.target)


if __name__ == "__main__":
    main()
