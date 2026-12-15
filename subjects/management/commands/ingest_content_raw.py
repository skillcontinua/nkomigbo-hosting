import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from subjects.models import Subject, Page

# Exact mapping of relative paths under content_raw/ to canonical Subject slugs
FILE_MAPPING = [
    # --- ODINALA (Four Market Days, Elements, Shrines, Deities) ---
    ("odinala", "ODINALA/EKE_FIRE IN IGBO SPIRITUALITY.docx", "Eke: Fire in Igbo Spirituality", "Elemental force of light, initiation, and creative spark", 10),
    ("odinala", "ODINALA/EKE SHRINES, DEITIES, GODS, GODDESSES, ROLES, ETC.docx", "Eke: Shrines, Deities, Roles, and Sacred Localities", "Tutelary forces, rituals, and civic duties associated with Eke", 11),
    ("odinala", "ODINALA/orie_water_second_in_igbo_marketday.odt", "Orie: Water and the Second Igbo Market Day", "Fluidity, purification, riverine commerce, and lunar rhythm", 12),
    ("odinala", "ODINALA/ORIE, WATER IN IGBO SPIRITUALITY.docx", "Orie: Water in Igbo Spirituality", "Cosmological significance of Mmiri and Orie observances", 13),
    ("odinala", "ODINALA/ORIE, SHRINES, DEITIES, GODS, GODDESSES, ROLES, DUTIES, SIGNIFICANCES, SYMBOL, LOCALITIES ETC.docx", "Orie: Shrines, Deities, Roles, and Sacred Localities", "Aquatic and communal shrines, symbols, and regional traditions of Orie", 14),
    ("odinala", "ODINALA/afo_earth_third_in_Igbo_marketday.odt", "Afo: Earth and the Third Igbo Market Day", "Stability, agricultural fertility, and grounding in Ala", 15),
    ("odinala", "ODINALA/IGBO SPIRITUALITY IN-DEPTH WITH AFO.docx", "Igbo Spirituality In-Depth with Afo", "Earth mysteries, harvest cycles, and Afo metaphysical principles", 16),
    ("odinala", "ODINALA/AFO, SHRINES DEITIES GODS GODDESSES ROLES DUTIES SIGNIFICANCES SYMBOL LOCALITIES ETC.docx", "Afo: Shrines, Deities, Roles, and Sacred Localities", "Earth shrines, ritual custodianship, and major Afo market centers", 17),
    ("odinala", "ODINALA/NKWO _AIR IN IGBO SPIRITUALITY.docx", "Nkwo: Air in Igbo Spirituality", "Breath, ancestral communion, and the fourth market day", 18),
    ("odinala", "ODINALA/NKWO, SHRINES, DEITIES, GODS, GODDESSES, ROLES DUTIES SIGNIFICANCES SYMBOL LOCALITIES ETC.docx", "Nkwo: Shrines, Deities, Roles, and Sacred Localities", "Deities, symbols, and sacred localities of Nkwo", 19),
    ("odinala", "ODINALA/IGBO SPIRITUALITY AND THE FOUR MARKET DAYS.docx", "Igbo Spirituality and the Four Market Days", "How Eke, Orie, Afo, and Nkwo structure ritual and daily life", 20),
    ("odinala", "ODINALA/THE 4 FORCES EKE, ORIE, AFO, NKWO COMBINATION.docx", "The Four Forces: Eke, Orie, Afo, and Nkwo in Combination", "Synthesis of Fire, Water, Earth, and Air in Igbo cosmology", 21),
    ("religion", "ODINALA/IGBO GODS AND GODDESSES.docx", "Igbo Pantheon: Deities, Alusi, and Cosmic Forces", "Structured survey of major Igbo deities, attributes, and domains", 20),

    # --- ISUAMA & ORIGINS -> HISTORY / PEOPLE / TRADITION / RELIGION ---
    ("history", "ISUAMA/IGBO NGIDI FOUNDER OF NDI IGBO.docx", "Igbo Ngidi: Ancestral Origins and Founding Traditions", "Genealogical memory and foundational narratives of Ndị Igbo", 10),
    ("history", "ISUAMA/OKE THE SECOND SON OF NGIDI.docx", "Oke, Second Son of Ngidi: Lineage Dispersal and Settlement", "Early migration tracks and clan formations in the Igbo heartland", 11),
    ("history", "ISUAMA/ISUAMA.docx", "Isuama: Heartland Civilization, History, and Cultural Matrix", "Overview of the Isuama core region in Igbo historical development", 12),
    ("history", "ISUAMA/ISUAMA TERRITORY.docx", "Isuama Territory: Geography, Boundaries, and Clan Clusters", "Spatial and historical mapping of Isuama communities", 13),
    ("history", "ISUAMA/ISUAMA TERRITORY 2.docx", "Isuama Territory (Part II): Town Federations and Historical Links", "Extended territorial notes and inter-community relations", 14),
    ("history", "ISUAMA/AMAIGBO IMPORTANCE IN ISUAMA.docx", "Amaigbo and Its Central Importance in Isuama History", "Ancestral crossroads, ritual primacy, and historical significance of Amaigbo", 15),
    ("history", "ISUAMA/ARO CONFEDERACY.docx", "The Aro Confederacy: Trade, Diplomacy, and Oracle Networks", "How Arochukwu merchants and settlements shaped regional history", 16),
    ("history", "ISUAMA/EZUMOHA COMMERCE JUJU CAVE.docx", "Ezumoha: Commerce, Sacred Caves, and Regional Exchange", "Historical trade corridors and sacred landmarks of Ezumoha", 17),
    ("history", "ISUAMA/ISUAMA_EZUMOHA.docx", "Isuama and Ezumoha: Historical Ties and Oral Traditions", "Primary archival notes on Isuama–Ezumoha heritage", 18),
    ("tradition", "ISUAMA/ISUAMA GOVERNANCE.docx", "Isuama Governance: Consensus, Titles, and Civic Order", "Indigenous political institutions and dispute resolution in Isuama", 10),
    ("religion", "ISUAMA/ISUAMA RELIGION.docx", "Isuama Religion: Sacred Cosmology, Shrines, and Priesthood", "Traditional religious institutions and spiritual observances in Isuama", 21),

    # --- IGBO FRATERNITY & NEIGHBORS -> PEOPLE / TRADITION ---
    ("people", "ISUAMA/IGBO SUB GROUPS.docx", "Igbo Sub-Groups: Regional Dialects, Ecology, and Kinship", "Comprehensive survey of Igbo cultural-geographical divisions", 10),
    ("people", "IGBO_FRATANITY/IGBO-EFIK LINK.docx", "The Igbo–Efik Historical and Cultural Link", "Trade, Nsibidi, Cross River kinship, and shared institutions", 11),
    ("people", "IGBO_FRATANITY/IGBO-IBIBIO LINK.docx", "The Igbo–Ibibio Historical and Cultural Link", "Borderland solidarity, migration, and cultural exchange", 12),
    ("people", "IGBO_FRATANITY/IGBO-IGALA LINK.docx", "The Igbo–Igala Historical and Cultural Link", "Niger–Benue confluence diplomacy, Nri–Idah ties, and frontier history", 13),
    ("tradition", "IGBO_FRATANITY/THE VARIOUS SOCIETIES AND CULTS.docx", "Indigenous Societies, Guilds, and Initiatory Institutions", "Okonko, Ekpe, Ozo, and civic-ritual associations across Igboland", 11),

    # --- LANGUAGE, ORTHOGRAPHY & SCRIPTS -> LANGUAGE1 / LANG2 ---
    ("language1", "igbo_alphabet.odt", "The 43-Letter Igbo Alphabet: Phonemic Inventory and Proof", "Complete phonological table restoring aspirated, nasalized, and labialized consonants", 10),
    ("language1", "MORE ON PHONEMES & SYNCHRONIZING WITH PC.docx", "Igbo Phonemes and Digital Keyboard Synchronization", "Encoding, Unicode input, and digital standardization for the 43-letter orthography", 11),
    ("language1", "mkomigbo/H-Effect-Final-Minimal-Pairs.html", "The H-Effect: Aspiration and Minimal Pairs Proof", "Interactive phonemic comparison demonstrating meaning changes under aspiration", 12),
    ("language1", "mkomigbo/Ndebe-49-Glyphs.html", "Ndebe Script: 49 Core Glyphs Reference", "Visual syllabary chart and structural guide to Ndebe characters", 13),
    ("lang2", "mkomigbo/Amuzhi-Tide-Professional.html", "Amuzhi Lunar-Tide Reference & Living Calendar Terms", "Ecological timekeeping vocabulary and lunar-phase terminology", 10),
]


def parse_docx(path: Path) -> str:
    W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    blocks = []
    with zipfile.ZipFile(path) as zf:
        xml_bytes = zf.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    for p in root.iter(f"{W_NS}p"):
        texts = [t.text for t in p.iter(f"{W_NS}t") if t.text]
        line = "".join(texts).strip()
        if not line:
            continue
        pstyle = ""
        pPr = p.find(f"{W_NS}pPr")
        if pPr is not None:
            ps = pPr.find(f"{W_NS}pStyle")
            if ps is not None:
                pstyle = ps.attrib.get(f"{W_NS}val", "")
        if "Heading1" in pstyle or "Title" in pstyle:
            blocks.append(f"<h2>{line}</h2>")
        elif "Heading" in pstyle:
            blocks.append(f"<h3>{line}</h3>")
        else:
            blocks.append(f"<p>{line}</p>")
    return "\n".join(blocks)


def parse_odt(path: Path) -> str:
    TEXT_NS = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
    blocks = []
    with zipfile.ZipFile(path) as zf:
        xml_bytes = zf.read("content.xml")
    root = ET.fromstring(xml_bytes)
    body = root.find(".//{urn:oasis:names:tc:opendocument:xmlns:office:1.0}text")
    if body is None:
        return ""
    for elem in body:
        tag = elem.tag
        full_text = "".join(elem.itertext()).strip()
        if not full_text:
            continue
        if tag == f"{TEXT_NS}h":
            blocks.append(f"<h2>{full_text}</h2>")
        elif tag == f"{TEXT_NS}list":
            items = []
            for li in elem.findall(f"{TEXT_NS}list-item"):
                li_txt = "".join(li.itertext()).strip()
                if li_txt:
                    items.append(f"<li>{li_txt}</li>")
            if items:
                blocks.append("<ul>\n" + "\n".join(items) + "\n</ul>")
        else:
            blocks.append(f"<p>{full_text}</p>")
    return "\n".join(blocks)


def parse_html(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="replace")
    body_match = re.search(r"<body[^>]*>(.*?)</body>", raw, flags=re.IGNORECASE | re.DOTALL)
    return body_match.group(1).strip() if body_match else raw.strip()


class Command(BaseCommand):
    help = "Non-destructively ingest curated documents from content_raw/ into canonical Nkomigbo subjects."

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true", help="Preview files without writing to DB")

    def handle(self, *args, **options):
        base_dir = Path("content_raw")
        dry_run = options["dry_run"]
        created_count = 0
        updated_count = 0
        skipped_count = 0
        touched_subjects = set()

        for subj_slug, rel_path, title, subtitle, order in FILE_MAPPING:
            fpath = base_dir / rel_path
            if not fpath.exists():
                self.stdout.write(self.style.WARNING(f"MISSING: {fpath}"))
                skipped_count += 1
                continue

            subj = Subject.objects.filter(slug=subj_slug).first()
            if not subj:
                self.stdout.write(self.style.ERROR(f"UNKNOWN SUBJECT: {subj_slug}"))
                skipped_count += 1
                continue

            ext = fpath.suffix.lower()
            if ext == ".docx":
                html = parse_docx(fpath)
            elif ext == ".odt":
                html = parse_odt(fpath)
            elif ext in (".html", ".htm"):
                html = parse_html(fpath)
            else:
                skipped_count += 1
                continue

            if not html.strip():
                self.stdout.write(self.style.WARNING(f"EMPTY CONTENT: {fpath}"))
                skipped_count += 1
                continue

            page_slug = f"{subj_slug}-{slugify(fpath.stem)[:65]}"
            if dry_run:
                self.stdout.write(f"[DRY-RUN] {subj_slug} -> {page_slug} ({len(html)} chars) | {title}")
                continue

            _, created = Page.objects.update_or_create(
                slug=page_slug,
                defaults={
                    "subject": subj,
                    "title": title,
                    "subtitle": subtitle,
                    "content": html,
                    "sources": f"Nkomigbo Primary Archive ({rel_path})",
                    "order": order,
                    "is_published": True,
                },
            )
            touched_subjects.add(subj)
            if created:
                created_count += 1
            else:
                updated_count += 1

        if not dry_run:
            for subj in touched_subjects:
                subj.page_count = Page.objects.filter(subject=subj, is_published=True).count()
                subj.save(update_fields=["page_count"])

            self.stdout.write(
                self.style.SUCCESS(
                    f"Ingestion complete: {created_count} created, {updated_count} updated, {skipped_count} skipped. "
                    f"Total published pages across Nkomigbo: {Page.objects.filter(is_published=True).count()}."
                )
            )
            for s in Subject.objects.filter(is_public=True).order_by("order"):
                self.stdout.write(f"  - {s.slug:12s} | {s.name:22s} | {s.page_count} pages")
