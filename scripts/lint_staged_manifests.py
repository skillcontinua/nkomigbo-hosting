import json
import pathlib
import unicodedata

MANIFEST_DIR = pathlib.Path(r"subjects\_manifests")
VALID_PROVENANCE = {"staged_unverified", "seeded_draft", "reviewed_draft", "attested"}
VALID_LINEAGE = {"documented_igbo", "diaspora_contested", "unverified_claim"}

errors = []
warnings = []

def check_nfc(path_label: str, val: str) -> None:
    if val and unicodedata.normalize("NFC", val) != val:
        errors.append(f"{path_label}: non-NFC string {val!r}")

if not MANIFEST_DIR.exists():
    raise SystemExit(f"Missing {MANIFEST_DIR}")

for path in sorted(MANIFEST_DIR.glob("*.json")):
    data = json.loads(path.read_text(encoding="utf-8"))
    if path.name == "persons_registry.json":
        entries = data.get("entries") or []
        seen_slugs = set()
        for idx, e in enumerate(entries):
            slug = str(e.get("person_slug") or "").strip()
            label = f"{path.name}[{idx}]({slug or '?'})"
            if not slug:
                errors.append(f"{label}: missing person_slug")
            elif slug.lower() in seen_slugs:
                errors.append(f"{label}: duplicate person_slug")
            else:
                seen_slugs.add(slug.lower())

            for field in ("canonical_name", "lifespan", "era", "summary"):
                check_nfc(f"{label}.{field}", str(e.get(field) or ""))

            prov = e.get("provenance_status")
            if prov not in VALID_PROVENANCE:
                errors.append(f"{label}: invalid provenance_status={prov!r}")

            lineage = e.get("lineage_status")
            if lineage not in VALID_LINEAGE:
                errors.append(f"{label}: invalid lineage_status={lineage!r}")
            elif lineage != "documented_igbo" and not (e.get("archive_refs") or []):
                warnings.append(f"{label}: {lineage} has no archive_refs yet")
    else:
        prov = data.get("provenance_status")
        if prov and prov not in VALID_PROVENANCE:
            errors.append(f"{path.name}: invalid provenance_status={prov!r}")
        for idx, e in enumerate(data.get("entries") or []):
            rel = str(e.get("rel") or "")
            check_nfc(f"{path.name}[{idx}].rel", rel)
            if not e.get("sha256_12"):
                warnings.append(f"{path.name}[{idx}]: missing sha256_12")

print(f"Checked {len(list(MANIFEST_DIR.glob('*.json')))} manifest files.")
print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
for msg in errors:
    print("  ERR :", msg)
for msg in warnings:
    print("  WARN:", msg)

raise SystemExit(1 if errors else 0)
