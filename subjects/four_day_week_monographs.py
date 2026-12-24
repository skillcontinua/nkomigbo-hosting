# C:\hosting\nkomigbo_hosting\subjects\four_day_week_monographs.py
import json
from pathlib import Path
import unicodedata

FOUR_DAY_MONOGRAPHS = {
    "eke": {
        "day_label": "Èkè",
        "element": "Ọkụ · East",
        "overview_url": "/subjects/odinala/four-day-week/eke/",
        "audio_static": "audio/amuzhi/onwa_ife_eke.mp3",
        "sections": {
            "rituals": {
                "title": "Ritual & Shrine Notes",
                "status": "Draft",
                "summary": "Town-by-town observance, dawn threshold framing, and libation protocols.",
            },
            "markets": {
                "title": "Market & Trade Geography",
                "status": "In Progress",
                "summary": "Ahịa Èkè networks, regional timing, and opening-cycle trade baselines.",
            },
            "gallery": {
                "title": "Visual Gallery & Symbols",
                "status": "In Progress",
                "summary": "Fire/threshold emblem, carvings, and orthography notes.",
            },
            "sources": {
                "title": "Primary Sources & Audio",
                "status": "Draft",
                "summary": "Oral histories, proverbs, onwa_ife_eke.mp3 reference notes, and archival citations.",
            },
        },
    },
    "orie": {
        "day_label": "Órìè",
        "element": "Mmiri · West",
        "overview_url": "/subjects/odinala/four-day-week/orie/",
        "sections": {
            "rituals": {
                "title": "Ritual & Shrine Notes",
                "status": "Draft",
                "summary": "Cleansing, reconciliation, dawn/pre-prayer bathing, white attire, and forgiveness rites.",
                "highlights": [
                    "Threshold framing around Mmiri (water) and western/sunset orientation.",
                    "Pre-prayer cleansing, white cloth conventions, and interpersonal reconciliation.",
                    "Town-specific shrine protocols requiring field verification before canonization.",
                ],
                "notes": [
                    "Drafting entry for Órìè ritual sequencing; separate lineage-bound observances from pan-Igbo calendar summaries.",
                ],
                "caveats": "Ritual order, shrine custodianship, and Ogwugwu / Amadioha associations vary across towns and clans.",
            },
            "markets": {
                "title": "Market & Trade Geography",
                "status": "In Progress",
                "summary": "Ahịa Órìè exchange cycles and regional trade-route notes.",
                "highlights": [
                    "Mapping Ahịa Órìè market days against neighboring Èkè, Àfọ̀, and Ǹkwọ̀ corridors.",
                    "Recording goods specialization and seasonal riverine/land access.",
                ],
                "notes": [
                    "Pending cross-check against town market rosters and archival gazetteers.",
                ],
            },
            "gallery": {
                "title": "Visual Gallery & Symbols",
                "status": "In Progress",
                "summary": "Mmiri vessel/wave emblem, western/sunset markers, and comparative notes.",
                "highlights": [
                    "Emblem asset: static/odinala/four-day-week/orie/emblem.svg.",
                    "Planned additions: water-vessel motifs, color/diacritic notes, and side-by-side four-day emblems.",
                ],
                "notes": [
                    "Visual metadata is provisional until paired with verified motif captions.",
                ],
            },
            "sources": {
                "title": "Primary Sources",
                "status": "Draft",
                "summary": "Mmiri bụ ndụ cosmology, orie_main.txt notes, and Ogwugwu / Amadioha variance caveats.",
                "highlights": [
                    "Mmiri bụ ndụ thematic anchor for Órìè commentary.",
                    "orie/orie_main.txt (10,435 chars) is present in four_day_source_extracts.json alongside .odt/.docx exports; audio_static remains unattached until verified.",
                ],
                "notes": [
                    "Attach external archival citations (e.g., I:\\NKOMIGBO_FILES exports) once normalized into repository docs.",
                ],
                "caveats": "Do not treat unverified deity attributions (Ogwugwu, Amadioha) as uniform across all Igbo sub-regions.",
            },
        },
    },
    "afo": {
        "day_label": "Àfọ̀",
        "element": "Ala · North",
        "overview_url": "/subjects/odinala/four-day-week/afo/",
        "sections": {
            "rituals": {"title": "Ritual & Shrine Notes", "status": "Draft", "summary": "Observances and kola/libation context."},
            "markets": {"title": "Market & Trade Geography", "status": "In Progress", "summary": "Ahịa Àfọ̀ corridors."},
            "gallery": {"title": "Visual Gallery & Symbols", "status": "In Progress", "summary": "Earth/kola emblem and diacritic notes."},
            "sources": {
                "title": "Primary Sources",
                "status": "Draft",
                "summary": "Archival excerpts and bibliography.",
                "source_extracts": [
                    {
                        "file": "ODINALA.docx",
                        "chars": 13236,
                        "excerpt": (
                            "ODINALA Odinala is not a religion, it is spirituality. It doesn't prosythelise, "
                            "doesn't look for converts, doesn't have bigotry. Informs you about do's and don'ts "
                            "with the resulting consequences. It is more of esoterism. The 4-day-week represent "
                            "the 4 elements of Nature. Eke is fire, Orie is water, Afo is earth, Nkwo is air. "
                            "They also represent the 4 cardinal points East, West, North and South. The months "
                            "follow the moon. Igbos have no other words for month and moon. Both are called onwa "
                            "in Igbo. Igbo believe is in quarternity as opposed to trinity. The quarternity is in "
                            "Eke, ORIE, AFO, Nkwo."
                        ),
                    },
                    {
                        "file": "FOUR FOLDS AFRICAN RELIGION.docx",
                        "chars": 15882,
                        "excerpt": (
                            "FOUR FOLDS AFRICAN RELIGION How do other African traditions view quaternity Several "
                            "African traditions give sacred importance to fourfold patterns, but there is no single "
                            "African doctrine of quaternity. Depending on the tradition, four may organise the "
                            "directions of the world, the stages of life, the movement of the sun, or primordial "
                            "conditions of creation. These are meaningful parallels to Igbo fourfold cosmology, "
                            "but they are not all versions of Eke-fire, Orie-water, Afọ-earth, and Nkwọ-air."
                        ),
                    },
                ],
            },
        },
    },
    "nkwo": {
        "day_label": "Ǹkwọ̀",
        "element": "Ikuku · South",
        "overview_url": "/subjects/odinala/four-day-week/nkwo/",
        "sections": {
            "rituals": {"title": "Ritual & Shrine Notes", "status": "Draft", "summary": "Closing-day customs and lineage records."},
            "markets": {"title": "Market & Trade Geography", "status": "In Progress", "summary": "Ahịa Ǹkwọ̀ cadence and regional notes."},
            "gallery": {"title": "Visual Gallery & Symbols", "status": "In Progress", "summary": "Wind/crossroads emblem and archival tags."},
            "sources": {"title": "Primary Sources", "status": "Draft", "summary": "Citations, burial/ancestral cross-links, and notes."},
        },
    },
}

FOUR_DAY_SOURCE_MANIFEST = {
    "eke": {
        "label": "\u00c8k\u00e8",
        "role": "opening/foundational market day in the four-day Igbo cycle",
        "scope": "Nsukka, Onitsha/Nri-Awka, and Owerri/Orlu comparisons pending elder attestation",
        "files": [
            "EKE ORIE AFO NKWO.docx",
            "four_forces_combined.txt",
            "eke/EKE & CHI.docx",
            "eke/EKE & CREATION.docx",
            "eke/EKE & RITUALS.docx",
            "eke/EKE SIGNIFICANCES.docx",
            "eke/EKE_FIRE IN IGBO SPIRITUALITY.docx",
            "eke/eke_igbo_spirituality.txt",
            "eke/THE SACRED FIRE.docx",
            "eke/EKE SHRINES, DEITIES, GODS, GODDESSES, ROLES, ETC.docx",
        ],
    },
    "orie": {
        "label": "\u00d3r\u00ec\u00e8",
        "role": "second market day in the four-day Igbo cycle",
        "scope": "town-specific market charters and oral histories pending archive verification",
        "files": [
            "EKE ORIE AFO NKWO.docx",
            "four_forces_combined.txt",
            "orie/ORIE RITUALS.docx",
            "orie/orie_main.txt",
            "orie/orie_water_second_in_igbo_marketday.odt",
            "orie/ORIE, WATER IN IGBO SPIRITUALITY.docx",
            "orie/SPIRITUAL SIGNIFICANCE OF ORIE.docx",
            "orie/ORIE, SHRINES, DEITIES, GODS, GODDESSES, ROLES, DUTIES, SIGNIFICANCES, SYMBOL, LOCALITIES ETC.docx",
        ],
    },
    "afo": {
        "label": "\u00c0f\u1ecd\u0300",
        "role": "third market day in the four-day Igbo cycle",
        "scope": "regional trade corridors and festival-day overlaps pending source IDs",
        "files": [
            "EKE ORIE AFO NKWO.docx",
            "four_forces_combined.txt",
            "afo/AFO RITUALS ONLY.docx",
            "afo/AFO RITUALS.docx",
            "afo/afo_earth_third_in_Igbo_marketday.odt",
            "afo/IGBO SPIRITUALITY IN-DEPTH WITH AFO.docx",
            "afo/SPIRITUAL SIGNIFICANCE OF AFO.docx",
            "afo/AFO, SHRINES DEITIES GODS GODDESSES ROLES DUTIES SIGNIFICANCES SYMBOL LOCALITIES ETC.docx",
        ],
    },
    "nkwo": {
        "label": "\u00cckw\u1ecd\u0300",
        "role": "fourth market day in the four-day Igbo cycle",
        "scope": "closing-cycle customs and compound calendars pending town-level cross-checks",
        "files": [
            "EKE ORIE AFO NKWO.docx",
            "four_forces_combined.txt",
            "nkwo/NKWO _AIR IN IGBO SPIRITUALITY.docx",
            "nkwo/RITUALS FOR NKWO.docx",
            "nkwo/SPIRITUAL SIGNIFICANCE OF NKWO.docx",
            "nkwo/NKWO, SHRINES, DEITIES, GODS, GODDESSES, ROLES DUTIES SIGNIFICANCES SYMBOL LOCALITIES ETC.docx",
        ],
    },
}

_SECTION_SUMMARIES = {
    "rituals": "{label} ritual and ceremonial notes ({role}) are queued for structured extraction; treat town-specific observances as draft until verified against primary field notes.",
    "markets": "{label} market-cycle records ({role}) track trading cadence, goods flow, and Amuzhi cross-links; verify local market charters before publication.",
    "gallery": "{label} emblem and visual references for {role}; attach provenance, archivist credit, and town captions before public release.",
    "sources": "{label} archive index ({role}) maps to I:\\NKOMIGBO_FILES\\ODINALA\\four_day_week\\ files: {files_preview}.",
}


def _nfc(value: str) -> str:
    return unicodedata.normalize("NFC", value) if isinstance(value, str) else value


def load_element_enrichment(slug: str, enrichment_path: Path) -> dict:
    key = (slug or "").lower()
    default = {
        "slug": key,
        "canonical_name": _nfc(key.title()),
        "orthography_variants": [],
        "elemental_role": "",
        "provenance_status": "unverified",
        "symbols": [],
        "deities": [],
        "media": [],
        "extended_sections": {
            "market_and_social_function": "",
            "proverbs_and_maxims": [],
            "regional_variations": [],
            "source_extract_ids": [],
        },
    }
    if not enrichment_path.exists():
        return default
    payload = json.loads(enrichment_path.read_text(encoding="utf-8"))
    raw = (payload.get("elements") or {}).get(key)
    if not isinstance(raw, dict):
        return default
    merged = {**default, **raw}
    merged["canonical_name"] = _nfc(merged["canonical_name"])
    merged["extended_sections"] = {
        **default["extended_sections"],
        **(raw.get("extended_sections") or {}),
    }
    return merged


def _merge_source_extracts(existing: list, incoming: list) -> list:
    merged = []
    seen = set()
    for entry in (existing or []) + (incoming or []):
        if not isinstance(entry, dict):
            continue
        key = entry.get("file") or json.dumps(entry, sort_keys=True, ensure_ascii=False)
        if key in seen:
            continue
        seen.add(key)
        merged.append(entry)
    return merged


_EXTRACTS_PATH = Path(__file__).with_name("four_day_source_extracts.json")
if _EXTRACTS_PATH.exists():
    _extracts_by_day = json.loads(_EXTRACTS_PATH.read_text(encoding="utf-8"))
    for _day, _entries in _extracts_by_day.items():
        _day_obj = FOUR_DAY_MONOGRAPHS.get(_day)
        if _day_obj and "sources" in _day_obj.get("sections", {}):
            _sec = _day_obj["sections"]["sources"]
            _sec["source_extracts"] = _merge_source_extracts(
                _sec.get("source_extracts"),
                _entries,
            )

for _day, _meta in FOUR_DAY_SOURCE_MANIFEST.items():
    _day_obj = FOUR_DAY_MONOGRAPHS.get(_day)
    if not _day_obj:
        continue
    _files_preview = ", ".join(_meta["files"][:4])
    _caveat = "Draft monograph entry (" + _meta["scope"] + ")."
    for _topic, _sec in _day_obj.get("sections", {}).items():
        _cur = (_sec.get("summary") or "").strip()
        if not _cur or _cur.lower().startswith(("todo", "placeholder", "draft")):
            _tpl = _SECTION_SUMMARIES.get(_topic)
            if _tpl:
                _sec["summary"] = _tpl.format(
                    label=_meta["label"],
                    role=_meta["role"],
                    files_preview=_files_preview,
                )
        _sec.setdefault("caveats", _caveat)

_ENRICHMENT_PATH = Path(__file__).with_name("four_day_monograph_enrichment.json")
if _ENRICHMENT_PATH.exists():
    _enrichment = json.loads(_ENRICHMENT_PATH.read_text(encoding="utf-8"))
    for _day, _day_obj in FOUR_DAY_MONOGRAPHS.items():
        _day_obj["enrichment"] = load_element_enrichment(_day, _ENRICHMENT_PATH)
        _day_cfg = _enrichment.get(_day)
        if not isinstance(_day_cfg, dict):
            continue
        _day_sections = _day_obj.get("sections", {})
        for _topic, _sec_cfg in _day_cfg.get("sections", {}).items():
            _target = _day_sections.get(_topic)
            if not isinstance(_target, dict):
                continue
            if _sec_cfg.get("highlights") and not _target.get("highlights"):
                _target["highlights"] = list(_sec_cfg["highlights"])
            if _sec_cfg.get("notes") and not _target.get("notes"):
                _target["notes"] = list(_sec_cfg["notes"])
            if _sec_cfg.get("caveats") and not _target.get("caveats"):
                _target["caveats"] = _sec_cfg["caveats"]