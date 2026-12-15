import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from django.core.management.base import BaseCommand
from subjects.models import Subject, Page

BELIEF_DIR = Path(r"I:\NKOMIGBO_FILES\BELIEF")

CHAPTERS = [
    {
        "slug": "belief-overview",
        "title": "Overview: Igbo Belief, Metaphysics, and Comparative Worldview",
        "subtitle": "Foundational concepts of Chukwu, Chi, Quaternity, and philosophical inquiry",
        "order": 0,
        "files": ["BELIEVES TYPES.docx", "BELIEVES,.docx", "TERMS.docx"],
    },
    {
        "slug": "chukwu-chi-and-igbo-metaphysics",
        "title": "Chukwu, Chi, and the Seven Realms (Ụwa Asaa)",
        "subtitle": "Supreme Creator, personal divine spark, and existential cosmology",
        "order": 1,
        "files": ["WHAT- WHO IS GOD.docx", "WHO, WHAT IS GOD.docx", "UWA ASAA.docx"],
    },
    {
        "slug": "ilo-uwa-reincarnation-and-ancestral-continuity",
        "title": "Ịlọ Ụwa, Metempsychosis, and Ancestral Continuity",
        "subtitle": "Cyclical return, soul transmigration, and moral accountability across lifetimes",
        "order": 2,
        "files": ["METEMPSYCHOSIS FULL.docx", "HEAVEN AND HELL PRINCIPLE.docx"],
    },
    {
        "slug": "quaternity-trinity-and-sacred-text-critique",
        "title": "Quaternity vs. Trinity: Nicaea and Sacred Textual Analysis",
        "subtitle": "Four-fold cosmic structure compared with post-Nicene Trinitarian doctrine",
        "order": 3,
        "files": ["QUARTERNITY.docx", "QUARTERNITY VS TRINITY.docx", "QUARTERNITY & BIBLE VERSES.docx", "NICAEA & TRINITY.docx"],
    },
    {
        "slug": "spinoza-hume-kant-and-philosophical-theology",
        "title": "Philosophical Theology: Spinoza, Hume, Kant, and Igbo Thought",
        "subtitle": "Deus Sive Natura, empiricism, and rational inquiry alongside African metaphysics",
        "order": 4,
        "files": ["GOD SPINOZAIC.docx", "god_hume.odt", "KANT CLAUDE.docx"],
    },
]


def read_doc_html(path: Path) -> str:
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
    return "\n".join(blocks)


class Command(BaseCommand):
    help = "Populate the Belief subject from I:\\NKOMIGBO_FILES\\BELIEF into Overview + 4 Uniqueness Pages."

    def handle(self, *args, **options):
        subj = Subject.objects.get(slug="belief")
        for ch in CHAPTERS:
            sections = []
            used_files = []
            for fname in ch["files"]:
                fpath = BELIEF_DIR / fname
                if fpath.exists():
                    body = read_doc_html(fpath)
                    if body:
                        section_heading = fpath.stem.replace("_", " ").title()
                        sections.append(f"<h2>{section_heading}</h2>\n{body}")
                        used_files.append(fname)
            if not sections:
                self.stdout.write(self.style.WARNING(f"No readable files for {ch['slug']}"))
                continue

            combined_html = "\n<hr>\n".join(sections)
            Page.objects.update_or_create(
                slug=ch["slug"],
                defaults={
                    "subject": subj,
                    "title": ch["title"],
                    "subtitle": ch["subtitle"],
                    "content": combined_html,
                    "sources": "Nkomigbo Archive — I:\\NKOMIGBO_FILES\\BELIEF (" + ", ".join(used_files) + ")",
                    "order": ch["order"],
                    "is_published": True,
                },
            )
            self.stdout.write(f"Saved [{ch['order']}] {ch['slug']} ({len(combined_html)} chars from {len(used_files)} files)")

        subj.page_count = Page.objects.filter(subject=subj, is_published=True).count()
        subj.save(update_fields=["page_count"])
        self.stdout.write(self.style.SUCCESS(f"Belief hub updated: {subj.page_count} total pages."))
