import json
import pathlib
from subjects.models import Subject

ARCHIVE_ROOT = pathlib.Path(r"I:\NKOMIGBO_FILES")
OUT_PATH = pathlib.Path(r"subjects\_subject_automation_triage.json")

ALIAS_GROUPS = {
    "esoteric": "esoterism",
    "lang2": "language2",
    "persons": "people",
}
SPECIALIZED_HUBS = {
    "amuzhi-calendar",
    "awag",
    "ndebe-49",
    "ndebe-glyphs",
    "nsibidi",
    "odinala",
}

archive_dirs = {}
if ARCHIVE_ROOT.exists():
    for p in ARCHIVE_ROOT.iterdir():
        if p.is_dir():
            archive_dirs[p.name.lower().replace(" ", "-").replace("_", "-")] = p.name

rows = list(Subject.objects.order_by("slug").values("slug", "name", "is_public"))
entries = []
counts = {"specialized_hub": 0, "alias_candidate": 0, "canonical_hub": 0}

for r in rows:
    slug = r["slug"]
    norm = slug.replace("_", "-")
    if slug in SPECIALIZED_HUBS:
        bucket = "specialized_hub"
        canonical_target = slug
    elif slug in ALIAS_GROUPS:
        bucket = "alias_candidate"
        canonical_target = ALIAS_GROUPS[slug]
    else:
        bucket = "canonical_hub"
        canonical_target = slug

    matched_folders = [
        orig for key, orig in archive_dirs.items()
        if norm in key or key in norm
    ]
    counts[bucket] += 1
    entries.append({
        "slug": slug,
        "name": r["name"],
        "is_public": r["is_public"],
        "bucket": bucket,
        "canonical_target": canonical_target,
        "archive_folder_matches": matched_folders,
    })

payload = {
    "total_subjects": len(rows),
    "public_subjects": sum(1 for r in rows if r["is_public"]),
    "archive_root_exists": ARCHIVE_ROOT.exists(),
    "bucket_counts": counts,
    "subjects": entries,
}

OUT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("Total:", payload["total_subjects"], "Public:", payload["public_subjects"], "Counts:", counts)
for e in entries:
    if e["bucket"] != "canonical_hub" or e["archive_folder_matches"]:
        print(f"{e['slug']:20} | {e['bucket']:15} | matches={e['archive_folder_matches']}")
