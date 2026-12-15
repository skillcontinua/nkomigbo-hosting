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
    return "\n".join(blocks)


ODINALA_CHAPTERS = [
    {
        "slug": "odinala-overview",
        "title": "Overview: Odinala — Sacred Cosmic Order, Deities, and Moral Law",
        "subtitle": "Foundational principles of Omenala, the four-fold African worldview, and Igbo deities",
        "order": 0,
        "paths": [
            r"ODINALA\ODINALA.docx",
            r"ODINALA\FOUR FOLDS AFRICAN RELIGION.docx",
            r"ODINALA\gods_goddesses\IGBO GODS AND GODDESSES.docx",
            r"ODINALA\CULTS IN IGBO LAND.docx",
        ],
    },
    {
        "slug": "four-market-days-and-four-elements-of-nature",
        "title": "Eke, Orie, Afo, Nkwo: The Four Market Days and Four Elements of Nature",
        "subtitle": "Eke (Fire), Orie (Water), Afo (Earth), Nkwo (Air) — Shrines, deities, roles, and sacred cycle",
        "order": 1,
        "paths": [
            r"ODINALA\four_day_week\THE 4 FORCES EKE, ORIE, AFO, NKWO COMBINATION.docx",
            r"ODINALA\four_day_week\IGBO SPIRITUALITY AND THE FOUR MARKET DAYS.docx",
            r"ODINALA\four_day_week\eke\EKE_FIRE IN IGBO SPIRITUALITY.docx",
            r"ODINALA\four_day_week\eke\EKE SHRINES, DEITIES, GODS, GODDESSES, ROLES, ETC.docx",
            r"ODINALA\four_day_week\orie\ORIE, WATER IN IGBO SPIRITUALITY.docx",
            r"ODINALA\four_day_week\orie\ORIE, SHRINES, DEITIES, GODS, GODDESSES, ROLES, DUTIES, SIGNIFICANCES, SYMBOL, LOCALITIES ETC.docx",
            r"ODINALA\four_day_week\afo\IGBO SPIRITUALITY IN-DEPTH WITH AFO.docx",
            r"ODINALA\four_day_week\afo\AFO, SHRINES DEITIES GODS GODDESSES ROLES DUTIES SIGNIFICANCES SYMBOL LOCALITIES ETC.docx",
            r"ODINALA\four_day_week\nkwo\NKWO _AIR IN IGBO SPIRITUALITY.docx",
            r"ODINALA\four_day_week\nkwo\NKWO, SHRINES, DEITIES, GODS, GODDESSES, ROLES DUTIES SIGNIFICANCES SYMBOL LOCALITIES ETC.docx",
        ],
    },
    {
        "slug": "oji-igbo-kolanut-ritual-lobes-and-okwa-oji",
        "title": "Ọjị Igbo: Kolanut Ritual, Divination of Lobes, and Ọkwá Ọjị Protocol",
        "subtitle": "Sacred hospitality, presentation bowls, lobe symbolism, gender rules, and breaking taboos",
        "order": 2,
        "paths": [
            r"ODINALA\kolanut\significances_oji\KOLANUT TO NDI IGBO.docx",
            r"ODINALA\kolanut\significances_oji\SYMBOLS OF OJI KOLANUT IN ODINALA.docx",
            r"ODINALA\kolanut\okwa_oji\OKWA OJI IN IGBO TRADITIONS.docx",
            r"ODINALA\kolanut\okwa_oji\IWA OJI KOLANUT BREAKING.docx",
            r"ODINALA\kolanut\lobes_symbols\FULL KOLANUT INTERPRETATIONS.docx",
            r"ODINALA\kolanut\lobes_symbols\PHYSICALLY IDENTIFYING MALE & FEMALE LOBES.docx",
            r"ODINALA\kolanut\lobes_symbols\TABOOS IN BREAKING & SHARING KOLANUT.docx",
        ],
    },
    {
        "slug": "ala-earth-goddess-and-omenala-moral-law",
        "title": "Ala (Ani), Nsọ Ala, and Ikpu Ala: Moral Law and Sacred Atonement",
        "subtitle": "Understanding sacrilege (Arụ), lineage consequences, and ritual cleansing of the Earth",
        "order": 3,
        "paths": [
            r"ODINALA\desecration\NSO ALA - SACRILEGE.docx",
            r"ODINALA\desecration\DESECRATION, SACRILEGE, ABOMINATION, ARU.docx",
            r"ODINALA\desecration\EFFECT OF DESECRATION ON A LINEAGE.docx",
            r"ODINALA\desecration\IKWU - IKPU ALA ATONEMENT.docx",
            r"ODINALA\sacred_objects\SACRED OBJECTS IN IGBO ODINALA.docx",
            r"ODINALA\sacred_objects\DIFFERENCE BETWEEN UHIE & ODO.docx",
        ],
    },
    {
        "slug": "ofo-na-ogu-symbol-of-truth-and-innocence",
        "title": "Ọfọ na Ogu, Libation (Ịgọ Mmụọ), and Ndị Ichie (Ancestral Communion)",
        "subtitle": "Consecrated staffs of justice, sacred libation prayers, and daily ancestral rites",
        "order": 4,
        "paths": [
            r"ODINALA\ofo\OFO IN ODINALA.docx",
            r"ODINALA\ofo\OFO NA OGU.docx",
            r"ODINALA\ofo\MAKE OFO ACTIVE - POTENT.docx",
            r"ODINALA\libation\LIBATIONS IN ODINALA.docx",
            r"ODINALA\libation\WORDINGS DURING LIBATIONS.docx",
            r"ODINALA\ndi_ichie\NDI ICHIE - ANCESTORS.docx",
            r"ODINALA\ndi_ichie\DAILY RITUALS FOR NDI ICHIE.docx",
        ],
    },
]

RELIGION_CHAPTERS = [
    {
        "slug": "religion-overview",
        "title": "Overview: World Religions from Ancient Civilizations to Modern Movements",
        "subtitle": "Comparative panorama of ancient mystery faiths, world religions, and contemporary spiritual currents",
        "order": 0,
        "paths": [
            r"RELIGION\LIST OF ANCIENT RELIGIONS.docx",
            r"RELIGION\List of religions all over.docx",
        ],
    },
    {
        "slug": "ancient-religions-and-sacred-cosmologies",
        "title": "Ancient Religions: Kemetic, Mesopotamian, Vedic, and Classical Traditions",
        "subtitle": "Early sacred architectures, solar/elemental theology, and foundational human spirituality",
        "order": 1,
        "paths": [
            r"BELIEF\list_of_ancient_religions.html",
            r"TRANSFER\EGYPT EDUCATION & TRAINING OF MOSES AND ISRAELITES EMERGENCE.docx",
        ],
    },
    {
        "slug": "abrahamic-and-eastern-world-religions",
        "title": "Abrahamic and Eastern Traditions: Scripture, Doctrine, and Historical Trajectory",
        "subtitle": "Comparative survey of Judaism, Christianity, Islam, Hinduism, Buddhism, and Taoism",
        "order": 2,
        "paths": [
            r"BELIEF\list_of_religions.html",
            r"TRANSFER\GROUPING THE BIBLE.docx",
        ],
    },
    {
        "slug": "colonial-missionary-encounters-and-indigenized-faith",
        "title": "Missionary Encounters, the 3 Cs, and African Indigenized Christianity",
        "subtitle": "Colonial religious instrumentalization versus indigenous African theological synthesis",
        "order": 3,
        "paths": [
            r"RELIGION\CHRISTIANITY, ISLAM EXPLOITATION,.docx",
            r"RELIGION\MISSIONARY UPHOLDS SLAVERY.docx",
            r"RELIGION\THE 3 C & ITS RESISTANCE.docx",
            r"RELIGION\How did African Christians indigenize their faith.docx",
        ],
    },
    {
        "slug": "new-age-syncretic-and-contemporary-spirituality",
        "title": "New Age, Syncretic, and Contemporary Global Spiritual Movements",
        "subtitle": "Modern metaphysical revivals, esoteric synthesis, and 21st-century religious pluralism",
        "order": 4,
        "paths": [
            r"TRANSFER\CLAIMS OF THE OWNERSHIP OF GOD.docx",
            r"BELIEF\THE FOUR WISE MEN.docx",
            r"BELIEF\THE FOURTH WISE MAN.docx",
        ],
    },
]


def build_hub(stdout, style, slug: str, chapters: list, clear_existing: bool = False):
    subj = Subject.objects.get(slug=slug)
    if clear_existing:
        deleted, _ = Page.objects.filter(subject=subj).delete()
        stdout.write(f"Cleared {deleted} misplaced pages from '{slug}'.")

    for ch in chapters:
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
            stdout.write(style.WARNING(f"No readable files for {ch['slug']}"))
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
        stdout.write(f"Saved [{slug}] [{ch['order']}] {ch['slug']} ({len(combined)} chars from {len(used)} files)")

    subj.page_count = Page.objects.filter(subject=subj, is_published=True).count()
    subj.save(update_fields=["page_count"])
    stdout.write(style.SUCCESS(f"'{slug}' updated: {subj.page_count} total pages."))


class Command(BaseCommand):
    help = "Move misplaced Odinala content out of Religion and rebuild both Odinala and Religion as 5-page hubs."

    def handle(self, *args, **options):
        build_hub(self.stdout, self.style, "odinala", ODINALA_CHAPTERS, clear_existing=True)
        build_hub(self.stdout, self.style, "religion", RELIGION_CHAPTERS, clear_existing=True)
