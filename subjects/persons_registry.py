import json
import pathlib
from django.contrib.staticfiles import finders

_BASE_DIR = pathlib.Path(__file__).resolve().parent
_REGISTRY_PATH = _BASE_DIR / "_manifests" / "persons_registry.json"
_STATIC_ROOT = _BASE_DIR.parent / "static"

LINEAGE_LABELS = {
    "documented_igbo": "Documented Igbo",
    "diaspora_contested": "Diaspora / Contested",
    "unverified_claim": "Unverified Claim",
}


def load_persons_registry() -> list[dict]:
    if not _REGISTRY_PATH.exists():
        return []
    try:
        payload = json.loads(_REGISTRY_PATH.read_text(encoding="utf-8"))
    except Exception:
        return []

    raw_entries = payload.get("entries") or []
    entries = []
    for item in raw_entries:
        if not isinstance(item, dict):
            continue
        slug = (item.get("person_slug") or "").strip()
        if not slug:
            continue

        status = (item.get("lineage_status") or "unverified_claim").strip()
        static_dir = _STATIC_ROOT / "subjects" / "persons" / slug
        images = []
        seen_names = set()

        for media in item.get("media") or []:
            if not isinstance(media, dict):
                continue
            rel = (media.get("source_media_rel") or "").strip()
            if not rel:
                continue
            filename = pathlib.PurePosixPath(rel).name
            if filename in seen_names:
                continue
            candidate_static = f"subjects/persons/{slug}/{filename}"
            if (static_dir / filename).is_file() or finders.find(candidate_static):
                images.append({
                    "static_path": candidate_static,
                    "filename": filename,
                    "provenance_status": media.get("provenance_status") or "staged_unverified",
                })
                seen_names.add(filename)

        entries.append({
            "person_slug": slug,
            "canonical_name": item.get("canonical_name") or slug,
            "alternate_names": list(item.get("alternate_names") or []),
            "lifespan": item.get("lifespan") or "",
            "era": item.get("era") or "",
            "strands": list(item.get("strands") or []),
            "lineage_status": status,
            "lineage_label": LINEAGE_LABELS.get(status, status),
            "is_caveated": status != "documented_igbo",
            "summary": item.get("summary") or "",
            "provenance_status": item.get("provenance_status") or "seeded_draft",
            "archive_refs": list(item.get("archive_refs") or []),
            "primary_image": images[0] if images else None,
            "gallery_images": images,
            "images": images[:1],
        })

    return entries
