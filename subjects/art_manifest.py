import json
import pathlib
import unicodedata

MANIFEST_PATH = pathlib.Path(__file__).resolve().parent / "_manifests" / "art_manifest.json"
STATIC_SUBJECTS_ROOT = pathlib.Path(__file__).resolve().parent.parent / "static" / "subjects"


def _nfc(value: str) -> str:
    return unicodedata.normalize("NFC", value).strip()


def load_art_manifest() -> list[dict]:
    if not MANIFEST_PATH.is_file():
        return []
    try:
        payload = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []

    raw_entries = payload.get("entries") if isinstance(payload, dict) else None
    if not isinstance(raw_entries, list):
        return []

    entries: list[dict] = []
    for item in raw_entries:
        if not isinstance(item, dict):
            continue
        rel = _nfc(str(item.get("rel") or ""))
        if not rel:
            continue
        rel_path = pathlib.PurePosixPath(rel)
        # Guard against traversal or escaping static/subjects/
        if rel_path.is_absolute() or ".." in rel_path.parts:
            continue
        on_disk = STATIC_SUBJECTS_ROOT.joinpath(*rel_path.parts).is_file()
        entries.append({
            "rel": rel,
            "static_url_path": f"subjects/{rel}",
            "collection_slug": _nfc(str(item.get("collection_slug") or "")),
            "collection_title": _nfc(str(item.get("collection_title") or "")),
            "folder": _nfc(str(item.get("folder") or "")),
            "sha256_12": str(item.get("sha256_12") or "").strip(),
            "provenance_status": str(item.get("provenance_status") or "staged_unverified").strip(),
            "archive_refs": list(item.get("archive_refs") or []),
            "exists_on_disk": on_disk,
        })
    return entries


def group_art_collections(entries: list[dict] | None = None) -> list[dict]:
    rows = entries if entries is not None else load_art_manifest()
    grouped: dict[str, dict] = {}
    for row in rows:
        slug = row.get("collection_slug") or "uncategorized"
        bucket = grouped.setdefault(slug, {
            "collection_slug": slug,
            "collection_title": row.get("collection_title") or slug,
            "folder": row.get("folder") or "",
            "items": [],
        })
        bucket["items"].append(row)
    return list(grouped.values())
