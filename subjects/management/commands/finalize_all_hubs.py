import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from django.core.management.base import BaseCommand
from subjects.models import Subject, Page

DRIVE_ROOT = Path(r"I:\NKOMIGBO_FILES")


def read_file_html(path: Path) -> str:
    ext = path.suffix.lower()
    blocks = []
    try:
        if ext == ".docx":
            W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
            with zipfile.ZipFile(path) as zf:
                root = ET.fromstring(zf.read("word/document.xml"))
            for p in root.iter(f"{W_NS}p"):
                line = "".join(t.text for t in p.iter(f"{W_NS}t") if t.text).strip()
                if not line:
                    continue
                pstyle = ""
                pPr = p.find(f"{W_NS}pPr")
                if pPr is not None and pPr.find(f"{W_NS}pStyle") is not None:
                    pstyle = pPr.find(f"{W_NS}pStyle").attrib.get(f"{W_NS}val", "")
                if "Heading1" in pstyle or "Title" in pstyle:
                    blocks.append(f"<h3>{line}</h3>")
                elif "Heading" in pstyle:
                    blocks.append(f"<h4>{line}</h4>")
                else:
                    blocks.append(f"<p>{line}</p>")
        elif ext == ".odt":
            TEXT_NS = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
            with zipfile.ZipFile(path) as zf:
                root = ET.fromstring(zf.read("content.xml"))
            body = root.find(".//{urn:oasis:names:tc:opendocument:xmlns:office:1.0}text")
            if body is not None:
                for elem in body:
                    txt = "".join(elem.itertext()).strip()
                    if not txt:
                        continue
                    if elem.tag == f"{TEXT_NS}h":
                        blocks.append(f"<h3>{txt}</h3>")
                    else:
                        blocks.append(f"<p>{txt}</p>")
        elif ext in (".html", ".htm"):
            raw = path.read_text(encoding="utf-8", errors="replace")
            m = re.search(r"<body[^>]*>(.*?)</body>", raw, flags=re.IGNORECASE | re.DOTALL)
            return m.group(1).strip() if m else raw.strip()
    except zipfile.BadZipFile:
        raw = path.read_text(encoding="utf-8", errors="ignore")
        cleaned = re.sub(r"[^\x09\x0A\x0D\x20-\x7E\u00A0-\u024F\u1E00-\u1EFF]", " ", raw)
        for line in cleaned.splitlines():
            line = " ".join(line.split()).strip()
            if len(line) > 25:
                blocks.append(f"<p>{line}</p>")
    return "\n".join(blocks)


FINAL_CONFIGS = {
    "history": {
        "clear": True,
        "chapters": [
            {
                "slug": "history-overview",
                "title": "Overview: Pre-Colonial Igbo Civilization, Migrations, and Historical Eras",
                "subtitle": "From ancient origins and Nri hegemony to regional trade confederacies",
                "order": 0,
                "paths": [
                    r"IGBO_HISTORY\IGBO SOCIETY BEFORE SLAVE TRADE.docx",
                    r"IGBO_HISTORY\IGBO SOCIETY AI GENERATED.docx",
                ],
            },
            {
                "slug": "history-ngidi-and-isuama-heartland",
                "title": "Igbo Ngidi, Oke, and the Isuama–Amaigbo Heartland",
                "subtitle": "Foundational genealogies, Amaigbo ancestral crossroads, and Isuama clan federations",
                "order": 1,
                "paths": [
                    r"IGBO_HISTORY\ISUAMA\IGBO NGIDI FOUNDER OF NDI IGBO.docx",
                    r"IGBO_HISTORY\ISUAMA\OKE THE SECOND SON OF NGIDI.docx",
                    r"IGBO_HISTORY\ISUAMA\AMAIGBO IMPORTANCE IN ISUAMA.docx",
                    r"IGBO_HISTORY\ISUAMA\ISUAMA.docx",
                    r"IGBO_HISTORY\ISUAMA\ISUAMA TERRITORY.docx",
                    r"IGBO_HISTORY\ISUAMA\ISUAMA TERRITORY 2.docx",
                    r"IGBO_HISTORY\ISUAMA CITIES.docx",
                ],
            },
            {
                "slug": "history-nri-kingdom-and-riverine-states",
                "title": "The Nri Kingdom and Riverine–Delta Igbo Polities",
                "subtitle": "Sacred ritual diplomacy of Nri alongside Ndoki, Opobo, Ubani, and Ogba",
                "order": 2,
                "paths": [
                    r"IGBO_HISTORY\NRI KINGDOM.docx",
                    r"IGBO_HISTORY\NDOKI, OPOBO, UBANI.docx",
                    r"IGBO_HISTORY\RIVERINE IGBO.docx",
                    r"IGBO_HISTORY\OGBA, EGI, USOMINI.docx",
                ],
            },
            {
                "slug": "history-aro-confederacy-and-ezumoha-commerce",
                "title": "The Aro Confederacy, Ezumoha, and Inland Commercial Corridors",
                "subtitle": "Long-distance trade fairs, oracle diplomacy, and sacred caves across the hinterland",
                "order": 3,
                "paths": [
                    r"IGBO_HISTORY\ARO CONFEDERACY.docx",
                    r"IGBO_HISTORY\ISUAMA\EZUMOHA COMMERCE JUJU CAVE.docx",
                    r"IGBO_HISTORY\ISUAMA\ISUAMA_EZUMOHA.docx",
                ],
            },
            {
                "slug": "history-first-european-encounters",
                "title": "Early European Explorers and the Eve of Colonial Penetration",
                "subtitle": "First documented inland contacts along the Niger and Cross River basins",
                "order": 4,
                "paths": [
                    r"IGBO_HISTORY\FIRST WHITE EXPLORERS IN IGBO LAND.docx",
                    r"IGBO_HISTORY\WHITE MAN EXPLORER IN IGBO LAND.docx",
                ],
            },
        ],
    },
    "culture": {
        "clear": True,
        "chapters": [
            {
                "slug": "culture-overview",
                "title": "Overview: Igbo Culture, Aesthetic Worldview, and Seasonal Rhythms",
                "subtitle": "How art, festival, masquerade, and lunar-ecological time weave communal life",
                "order": 0,
                "paths": [
                    r"CULTURE\IGBO CULTURE, WORLD VIEW.docx",
                    r"CULTURE\IGBO CULTURE.docx",
                ],
            },
            {
                "slug": "igu-afo-and-the-13-month-lunar-calendar",
                "title": "Ịgụ Afọ & the 13-Ọnwa Amuzhi Calendar: Time, Intercalary Day & New Year",
                "subtitle": "The 4-day week, 13 lunar months, leap-day reckoning, and annual New Year declaration",
                "order": 4,
                "paths": [
                    r"IGU AFO\IGU AFO FESTIVAL.docx",
                    r"IGU AFO\THE 13 MONTHS EXPLAINED.docx",
                    r"IGU AFO\THE 4-DAY-WEEK & THE 13 MONTHS.docx",
                    r"IGU AFO\THE LAST THREE MONTHS OF THE 13 MONTH YEAR.docx",
                    r"IGU AFO\INTERCALARY DAY- LEAP YEAR.docx",
                    r"IGU AFO\LAST DAY INTERCALARY DAY.docx",
                    r"IGU AFO\NEW YEAR DECLARATION.docx",
                ],
            },
        ],
    },
    "people": {
        "clear": False,
        "chapters": [
            {
                "slug": "people-overview",
                "title": "Overview: Ndị Igbo — Collective Identity, Clans, and Regional Kinship",
                "subtitle": "Demographic breadth, sub-group diversity, and historical fraternity with neighbors",
                "order": 0,
                "paths": [
                    r"IGBO_HISTORY\ISUAMA\IGBO SUB GROUPS.docx",
                ],
            },
            {
                "slug": "anioma-riverine-and-borderland-igbo",
                "title": "Anioma, Oru, and Igbo Communities in Kogi, Benue & Cross River",
                "subtitle": "Western Niger, riverine, and northern/eastern frontier Igbo populations",
                "order": 3,
                "paths": [
                    r"IGBO\ANIOMA STATE IGBOS.docx",
                    r"IGBO_HISTORY\ORU IGBO.docx",
                    r"IGBO_HISTORY\IGBOS IN KOGI, BENUE &CROSS RIVER STATES (1).docx",
                ],
            },
            {
                "slug": "igbo-fraternity-efik-ibibio-igala",
                "title": "Igbo Fraternity: Historical & Cultural Links with Efik, Ibibio, and Igala",
                "subtitle": "Shared migrations, Nsibidi, Cross River trade, and Niger–Benue confluence ties",
                "order": 4,
                "paths": [
                    r"MKOMIGBO_VITAL_FILES\IGBO_FRATANITY\IGBO-EFIK LINK.docx",
                    r"MKOMIGBO_VITAL_FILES\IGBO_FRATANITY\IGBO-IBIBIO LINK.docx",
                    r"MKOMIGBO_VITAL_FILES\IGBO_FRATANITY\IGBO-IGALA LINK.docx",
                ],
            },
        ],
    },
    "language1": {
        "clear": True,
        "chapters": [
            {
                "slug": "language1-overview",
                "title": "Overview: The 43-Letter Orthography Proof and Indigenous Scripts",
                "subtitle": "Restoring phonemic precision to written Igbo alongside Nsibidi and Ndebe",
                "order": 0,
                "paths": [
                    r"MKOMIGBO_VITAL_FILES\igbo_alphabet.odt",
                ],
            },
            {
                "slug": "h-effect-aspiration-and-minimal-pairs",
                "title": "The H-Effect: Aspiration, Nasalization, and Minimal Pairs Proof",
                "subtitle": "Empirical lexical contrasts proving why 43 letters are indispensable in Igbo",
                "order": 1,
                "paths": [
                    r"MKOMIGBO_VITAL_FILES\mkomigbo\H-Effect-Final-Minimal-Pairs.html",
                ],
            },
            {
                "slug": "ndebe-49-glyphs-and-nsibidi",
                "title": "Nsibidi Ideographs and the Ndebe 49-Glyph Syllabic Script",
                "subtitle": "Indigenous graphic heritage and modern tone-accurate syllabic writing",
                "order": 2,
                "paths": [
                    r"MKOMIGBO_VITAL_FILES\mkomigbo\Ndebe-49-Glyphs.html",
                ],
            },
            {
                "slug": "phonemes-and-pc-keyboard-synchronization",
                "title": "Igbo Phonemes and Digital PC Keyboard Synchronization",
                "subtitle": "Unicode mapping and practical computer input for the 43-letter alphabet",
                "order": 4,
                "paths": [
                    r"MKOMIGBO_VITAL_FILES\MORE ON PHONEMES & SYNCHRONIZING WITH PC.docx",
                ],
            },
        ],
    },
    "lang2": {
        "clear": False,
        "chapters": [
            {
                "slug": "lang2-overview",
                "title": "Overview: Living Igbo Grammar, Tonal Precision, and Lexical Wealth",
                "subtitle": "Vowel harmony, prosodic tone, dialect continuity, and Ọba Okwu",
                "order": 0,
                "paths": [
                    r"MKOMIGBO_VITAL_FILES\mkomigbo\Amuzhi-Tide-Professional.html",
                ],
            },
            {
                "slug": "oba-okwu-and-utoasusu-igbo",
                "title": "Ọba Okwu & Ụtọasụsụ Igbo: Lexicon, Idioms, and Rhetorical Mastery",
                "subtitle": "Curated Igbo vocabulary, expressions, and grammatical elegance",
                "order": 4,
                "paths": [
                    r"Oba Okwu\ỌBA UTỌASỤSỤ IGBO.docx",
                    r"Oba Okwu\ỌBA-MKPURUOKWU 4.docx",
                    r"Oba Okwu\oba mkpuruokwu(edited).odt",
                ],
            },
        ],
    },
}


class Command(BaseCommand):
    help = "Finalize history, culture, people, language1, and lang2 into the 5-page pattern and export fixture."

    def handle(self, *args, **options):
        # 1. Remove the older duplicate stub in 'tradition' that was superseded by the richer Kolanut protocol page
        Page.objects.filter(subject__slug="tradition", slug="oji-igbo-kolanut-protocol-and-blessing", order=1).exclude(
            sources__startswith="Nkomigbo Archive"
        ).delete()

        # 2. Re-add the 3 canonical Culture pages (Iri Ji, Uli, Mmonwu) after clearing legacy mixed links
        from subjects.management.commands.seed_nkomigbo_content import ENRICHED_PAGES

        for slug, cfg in FINAL_CONFIGS.items():
            subj = Subject.objects.get(slug=slug)
            if cfg["clear"]:
                Page.objects.filter(subject=subj).delete()

            for ch in cfg["chapters"]:
                sections = []
                used = []
                for rel in ch["paths"]:
                    fpath = DRIVE_ROOT / rel
                    if fpath.exists():
                        body = read_file_html(fpath)
                        if body:
                            heading = fpath.stem.replace("_", " ").title()
                            sections.append(f"<h2>{heading}</h2>\n{body}")
                            used.append(rel)
                if not sections:
                    continue
                combined = "\n<hr>\n".join(sections)
                Page.objects.update_or_create(
                    slug=ch["slug"],
                    defaults={
                        "subject": subj,
                        "title": ch["title"],
                        "subtitle": ch["subtitle"],
                        "content": combined,
                        "sources": "Nkomigbo Archive — I:\\NKOMIGBO_FILES (" + ", ".join(used) + ")",
                        "order": ch["order"],
                        "is_published": True,
                    },
                )

        # Re-hydrate core Culture & Language1 chapters from ENRICHED_PAGES so they sit at orders 1..3
        for e_slug in ("culture", "language1"):
            subj = Subject.objects.get(slug=e_slug)
            for pdata in ENRICHED_PAGES.get(e_slug, []):
                order_val = 3 if (e_slug == "language1" and pdata["order"] == 2) else pdata["order"]
                Page.objects.update_or_create(
                    slug=pdata["slug"],
                    defaults={
                        "subject": subj,
                        "title": pdata["title"],
                        "subtitle": pdata["subtitle"],
                        "content": pdata["content"],
                        "sources": pdata["sources"],
                        "order": order_val,
                        "is_published": True,
                    },
                )

        # Sync page_count on all 22 subjects
        for s in Subject.objects.all():
            s.page_count = Page.objects.filter(subject=s, is_published=True).count()
            s.save(update_fields=["page_count"])

        # Export all published pages to subjects/fixtures/legacy_pages.json for Render deployment
        fixture_path = Path("subjects/fixtures/legacy_pages.json")
        fixture_path.parent.mkdir(parents=True, exist_ok=True)
        export_data = []
        for p in Page.objects.filter(is_published=True).select_related("subject").order_by("subject__order", "order"):
            export_data.append({
                "subject_slug": p.subject.slug,
                "slug": p.slug,
                "title": p.title,
                "subtitle": p.subtitle,
                "content": p.content,
                "content_enhanced": p.content_enhanced,
                "sources": p.sources,
                "order": p.order,
            })
        fixture_path.write_text(json.dumps(export_data, ensure_ascii=False, indent=2), encoding="utf-8")

        self.stdout.write(self.style.SUCCESS(f"Exported {len(export_data)} published pages to {fixture_path}."))
        for s in Subject.objects.filter(is_public=True).order_by("order"):
            self.stdout.write(f"  - {s.slug:12s} | {s.name:22s} | {s.page_count} pages")
