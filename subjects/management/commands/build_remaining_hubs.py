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


HUB_CONFIGS = {
    "tradition": [
        {
            "slug": "tradition-overview",
            "title": "Overview: Igbo Traditions, Civic Institutions, and Sacred Rites of Passage",
            "subtitle": "Foundational social architecture from kinship assemblies to lifecycle ceremonies",
            "order": 0,
            "paths": [
                r"TRADITIONS\IGBO TRADITIONS.docx",
                r"TRADITIONS\DEEPER IGBO CONCEPTS.docx",
                r"TRADITIONS\PALM WINE\PALM WINE AND SIGNIFICANCES.docx",
            ],
        },
        {
            "slug": "oji-igbo-kolanut-protocol-and-blessing",
            "title": "Ọjị Igbo in Social Protocol: Hospitality, Ọkwá Ọjị, and Assembly Etiquette",
            "subtitle": "How kolanut establishes peace, visitor honors, Umuada rulings, and gathering solemnity",
            "order": 1,
            "paths": [
                r"ODINALA\kolanut\okwa_oji\OKWA OJI IN IGBO TRADITIONS.docx",
                r"ODINALA\kolanut\okwa_oji\SIGNIFICANCES OF THE PRESENTATION ON KOLANUT BOWL.docx",
                r"ODINALA\kolanut\okwa_oji\REFUSAL OF KOLANUT BOWEL.docx",
                r"ODINALA\kolanut\okwa_oji\RETURNING KOLANUT BOWEL WITH OUT SPEECH.docx",
                r"ODINALA\kolanut\VISITORS BRINGING KOLANUT.docx",
                r"ODINALA\kolanut\WHAT HAPPENS TO THE VISITORS KOLANUT.docx",
                r"ODINALA\kolanut\SPEAKER OF DIFFERENT LANGUAGE AND KOLANUT BOWEL.docx",
                r"ODINALA\kolanut\UMUADA AND KOLANUT.docx",
                r"ODINALA\kolanut\UMUADA & KOLANUT DISPUTES.docx",
                r"ODINALA\kolanut\iwa_oji\KOLANUT SHARING.docx",
            ],
        },
        {
            "slug": "ozo-title-institution-and-moral-authority",
            "title": "Umunna, Nze na Ọzọ, and Village Governance",
            "subtitle": "Patrilineal consensus, moral integrity, and indigenous civic leadership",
            "order": 2,
            "paths": [
                r"TRADITIONS\UMUNNA\UMUNNA SYSTEM.docx",
                r"IGBO_HISTORY\ISUAMA\ISUAMA GOVERNANCE.docx",
            ],
        },
        {
            "slug": "umunna-umuada-and-ogbo-governance",
            "title": "Umuada, Inyom Di, and Women's Constitutional Sanctions",
            "subtitle": "How daughters of the lineage and wives' guilds arbitrate disputes and enforce peace",
            "order": 3,
            "paths": [
                r"TRADITIONS\UMUADA\UMUADA IN IGBO TRADITIONS.docx",
                r"TRADITIONS\UMUADA\UMUADA AND RESOLUTION OF MARRIAGES.docx",
                r"TRADITIONS\ALU ALU\ALU ALU, INYOM DI.docx",
                r"TRADITIONS\ALU ALU\NWUNYEDI ASSOCIATIONS.docx",
                r"TRADITIONS\POWER OF WOMEN\AMU AMU & ALU ALU IN CONFLICT RESOLUTIONS.docx",
                r"TRADITIONS\POWER OF WOMEN\TRADITIONAL POWER OF WOMEN AND LEGAL LIMITATIONS.docx",
            ],
        },
        {
            "slug": "igba-nkwu-marriage-and-naming-rites",
            "title": "Igba Nkwụ (Marriage) & Ikwa Ozu (Funeral & Reconciliation Rites)",
            "subtitle": "Lifecycle ceremonies from wine-carrying and naming to ancestral obsequies",
            "order": 4,
            "paths": [
                r"TRADITIONS\MARRIAGE\igbo_marriage.odt",
                r"TRADITIONS\MARRIAGE\MARRIAGE LIST.docx",
                r"TRADITIONS\MARRIAGE\BRIDE PRICE.docx",
                r"TRADITIONS\MARRIAGE\IGBA NKWU.docx",
                r"TRADITIONS\MARRIAGE\ACCEPTING & DRINKING THE WINE.docx",
                r"TRADITIONS\NAMING\igbo_naming.odt",
                r"TRADITIONS\FUNERAL\IGBO FUNERALS.docx",
                r"TRADITIONS\FUNERAL\FUNERALS IKWA OZU.docx",
                r"TRADITIONS\FUNERAL\second_burial.odt",
                r"TRADITIONS\RECONCILIATION RITES.docx",
            ],
        },
    ],
    "slavery": [
        {
            "slug": "slavery-overview",
            "title": "Overview: Enslavement, Cosmology, and Igbo Resistance Across the Atlantic",
            "subtitle": "From pre-colonial context and Bight of Biafra ports to diaspora spiritual defiance",
            "order": 0,
            "paths": [
                r"IGBO_HISTORY\PRE COLONIAL SLAVERY.docx",
                r"IGBO_HISTORY\SLAVERY ADVENT.docx",
                r"SLAVBERY\SLAVERY & COLONIALISM.docx",
            ],
        },
        {
            "slug": "transatlantic-era-and-bight-of-biafra",
            "title": "Bight of Biafra, Aro Networks, and Ibini Ukpabi",
            "subtitle": "Inland trade corridors, oracle judicial systems, and coastal embarkation ports",
            "order": 1,
            "paths": [
                r"IGBO\IBINI UKPABI SLAVERY SET-UP.docx",
                r"IGBO\IBINI UKPABI & SLAVERY SUSTAINANCE.docx",
                r"IGBO_HISTORY\ARO CONFEDERACY.docx",
            ],
        },
        {
            "slug": "igbo-landing-and-diaspora-resistance",
            "title": "Igbo Landing (1803), Bussa of Barbados, and Collective Defiance",
            "subtitle": "St. Simons Island, Caribbean uprisings, and the refusal of chattel bondage",
            "order": 3,
            "paths": [
                r"SLAVBERY\MAIN IGBO LANDING NARRATIVE.docx",
                r"SLAVBERY\BRIEF ON IGBO LANDING.docx",
                r"SLAVBERY\BUSSA OF BARBADOS.docx",
                r"SLAVBERY\IGBO RESISTANCE IN SLAVERY IN THE AMERICAS.docx",
            ],
        },
        {
            "slug": "chi-soul-and-spiritual-resistance-in-diaspora",
            "title": "Chi, Soul Concepts, Obeah, and Cultural Preservation Under Enslavement",
            "subtitle": "How Igbo cosmology sustained identity and emancipation movements in the Americas",
            "order": 4,
            "paths": [
                r"SLAVBERY\CHI THE SOUL IN SLAVERY.docx",
                r"SLAVBERY\IGBO COSMOLOGY & SLAVERY RESISTANCE.docx",
                r"SLAVBERY\OBEAH, IGBO SPIRITUALITY & EMANCIPATION OF SLAVES.docx",
                r"SLAVBERY\THE CONCEPT OF SOUL & SLAVERY OF THE How did enslavement alter African soul concepts.docx",
            ],
        },
    ],
    "persons": [
        {
            "slug": "persons-overview",
            "title": "Overview: Pioneers, Statesmen, Abolitionists, and Thinkers of Igboland",
            "subtitle": "Biographical portraits across four centuries of global letters, commerce, and statecraft",
            "order": 0,
            "paths": [
                r"ENGR OFOMATA.docx",
                r"LOTANNA.docx",
                r"OWEN TRIBUTE.docx",
            ],
        },
        {
            "slug": "olaudah-equiano-and-early-igbo-autobiography",
            "title": "Olaudah Equiano, Ottobah Cugoano, and the Sons of Africa",
            "subtitle": "18th-century Igbo autobiographical testimony and London's abolitionist vanguard",
            "order": 1,
            "paths": [
                r"IGBO_PEOPLE\OLAUDA EQUIANO.docx",
                r"IGBO_PEOPLE\ALAUDA EQUIANO & ABOLITION.docx",
                r"IGBO_PEOPLE\WHAT HAPPENED TO OLAUDA EQUIANO.docx",
                r"IGBO_PEOPLE\DAUGHTERS OF OLAUDA EQUIANO.docx",
                r"IGBO_PEOPLE\SONS OF AFRICA GROUP.docx",
                r"IGBO_PEOPLE\Tell me more about Ottobah Cugoano.docx",
            ],
        },
        {
            "slug": "ja-ja-of-opobo-and-palm-oil-sovereignty",
            "title": "King Jaja of Opobo: Merchant-King and Anti-Imperial Strategist",
            "subtitle": "Bonny Canoe House mastery, the founding of Opobo, and resistance to British monopoly",
            "order": 2,
            "paths": [
                r"IGBO_PEOPLE\JAJA OF OPOBO.docx",
                r"IGBO_PEOPLE\JAJA VS BONNY OIL TRADE.docx",
                r"IGBO_PEOPLE\JAJA & EUROPEAN TRADERS.docx",
                r"IGBO_PEOPLE\JAJA’S KIDNAP.docx",
                r"IGBO_PEOPLE\JAJA TRIAL.docx",
            ],
        },
        {
            "slug": "azikiwe-mbonu-ojike-and-eyo-ita",
            "title": "Nnamdi Azikiwe, Mbonu Ojike, and Eyo Ita: Independence Vanguard",
            "subtitle": "Pan-African journalism, 'Boycott the Boycottables,' and Eastern Region parliamentary history",
            "order": 3,
            "paths": [
                r"NIGERIA\EAST\NNAMDI AZIKIWE.docx",
                r"NIGERIA\EAST\MBONU OJIKE.docx",
                r"NIGERIA\EAST\MBONU OJIKE DEATH.docx",
                r"NIGERIA\EAST\AZIKIWE, EYO ITA, MBONU OJIKE.docx",
            ],
        },
    ],
    "pogrom": [
        {
            "slug": "pogrom-overview",
            "title": "Overview: Pre-Independence Massacres (1945, 1953) and the 1966 Pogroms",
            "subtitle": "Structural roots, recurring waves of anti-Igbo violence, and forced displacement",
            "order": 0,
            "paths": [
                r"POGROM\POGROMS.docx",
            ],
        },
        {
            "slug": "1945-jos-and-1953-kano-massacres",
            "title": "The 1945 Jos and 1953 Kano Massacres: Early Warning Signs",
            "subtitle": "Constitutional tensions, targeted attacks on Easterners, and colonial response",
            "order": 1,
            "paths": [
                r"POGROM\1945 JOS & 1953 KANO KILLINGS.docx",
                r"POGROM\JOS 1945 MASSACRE IN DETAILS.docx",
                r"POGROM\1953 MASSACRE OF IGBOS IN KANO.docx",
                r"POGROM\1953 RIOT EFFECT ON NIGERIA’S INDEPENDENCE.docx",
            ],
        },
        {
            "slug": "1966-pogroms-chronology-and-mass-displacement",
            "title": "The 1966 Coups, Counter-Coup, and Mass Exodus of Over 1.5 Million Survivors",
            "subtitle": "January & July 1966 upheavals, Col. Fajuyi's sacrifice, and nationwide pogroms",
            "order": 2,
            "paths": [
                r"COUP\1966 COUP.docx",
                r"COUP\FAJUYI -1966 COUP.docx",
            ],
        },
        {
            "slug": "british-policy-and-colonial-reaction-to-pogroms",
            "title": "British Policy and Colonial Official Reactions to the Riots",
            "subtitle": "Archival examination of British administrative posture during Nigeria's crises",
            "order": 4,
            "paths": [
                r"POGROM\BRITAIN IN NIGERIA CONFLICTS.docx",
                r"POGROM\BRITISH REACTION TO THE RIOTS.docx",
            ],
        },
    ],
    "nigeria": [
        {
            "slug": "nigeria-overview",
            "title": "Overview: Amalgamation, Regional Federalism, and the Igbo Question in Nigeria",
            "subtitle": "Constitutional evolution, marginalization debates, and regional political dynamics",
            "order": 0,
            "paths": [
                r"IGBO\IGBO MARGINALIZATION IN NIGERIA.docx",
            ],
        },
        {
            "slug": "eastern-region-politics-and-acb-tribunal",
            "title": "Eastern Region Politics, House Crises, and the ACB Tribunal",
            "subtitle": "Parliamentary history in Enugu and the African Continental Bank inquiry",
            "order": 1,
            "paths": [
                r"NIGERIA\EAST\EASTERN HOUSE CRISES.docx",
                r"NIGERIA\EAST\ACB FINDINGS ON AZIKIWE.docx",
                r"NIGERIA\EAST\ACB TRIBUNAL ZIKS INVOLVEMENT.docx",
            ],
        },
        {
            "slug": "western-region-crisis-and-operation-wetie",
            "title": "Western Region Crisis, Awolowo's Trial, and Operation Wetie",
            "subtitle": "Action Group split, judicial battles, and the breakdown of First Republic order",
            "order": 2,
            "paths": [
                r"NIGERIA\OPERATION WETIE.docx",
                r"NIGERIA\JUDICIARY & POLITICAL TRAJECTORY IN WESTERN NIGERIA CRISES.docx",
                r"NIGERIA\WEST\AWOLOWO'S ALOCUTUS.docx",
                r"NIGERIA\WEST\AWOLOWO'S COURTS DEFENSE.docx",
            ],
        },
        {
            "slug": "northern-and-midwest-first-republic-dynamics",
            "title": "Northern & Mid-West Dynamics: Emir of Kano Dethronement and Okotie-Eboh",
            "subtitle": "Regional power struggles across Kaduna, Kano, and Benin in the First Republic",
            "order": 3,
            "paths": [
                r"NIGERIA\NORTH\AHMADU BELLO, TAFAWA BELEWA & LADOKI AKINTOLA – ADVENT OF NIGERIA CRISES.docx",
                r"NIGERIA\NORTH\DETHRONEMENT OF EMIR OF KANO FORCED BY AHMADU BELLO.docx",
                r"NIGERIA\MID WEST\FRANCIS OKOTIE EBOH.docx",
            ],
        },
    ],
    "struggles": [
        {
            "slug": "struggles-overview",
            "title": "Overview: Five Centuries of Igbo Anti-Colonial and Intellectual Resistance",
            "subtitle": "From armed defense and women's mass movements to ideological and literary decolonization",
            "order": 0,
            "paths": [
                r"RESISTANCE THROUGH WRITINGS.docx",
                r"COLONIZATION\RESISTING COLONIAL IDEOLOGIES.docx",
            ],
        },
        {
            "slug": "ekumeku-movement-western-igbo-resistance",
            "title": "The Ekumeku Movement (1883–1914): Anioma Guerrilla Defense",
            "subtitle": "Thirty years of decentralized resistance against the Royal Niger Company",
            "order": 1,
            "paths": [
                r"NIGERIA\EAST\EKUMKU RESISTANCE.docx",
            ],
        },
        {
            "slug": "ogu-umunwanyi-1929-womens-war",
            "title": "Ọgụ Ụmụnwanyị (1929): The Igbo Women's War Against Warrant Chiefs",
            "subtitle": "Oloko, Aba, and Owerri — How women's market networks dismantled colonial taxation",
            "order": 2,
            "paths": [
                r"NIGERIA\EAST\ABA WOMEN UPRISING.docx",
            ],
        },
        {
            "slug": "colonizing-tools-and-resistance-to-the-3-cs",
            "title": "Colonizing Tools, the 3 Cs, and Cultural Self-Preservation",
            "subtitle": "Deconstructing Commerce, Christianity, and Civilization as instruments of conquest",
            "order": 4,
            "paths": [
                r"COLONIZATION\COLONIZATION.docx",
                r"COLONIZATION\COLONIZING TOOLS & METHODS.docx",
                r"COLONIZATION\RELIGION, THE COLONIZERS’ TOOL.docx",
                r"SLAVBERY\THE 3Cs THE ROGUE.docx",
            ],
        },
    ],
    "biafra": [
        {
            "slug": "biafra-overview",
            "title": "Overview: From Pre-Colonial Igbo Society to the Biafran Struggle",
            "subtitle": "Historical trajectory, sovereignty declaration, and collective memory",
            "order": 0,
            "paths": [
                r"IGBO_HISTORY\IGBO SOCIETY FROM PRECOLONIAL TO BIAFRA & IMAGINATION.docx",
            ],
        },
        {
            "slug": "balkanization-and-geopolitics-of-biafra",
            "title": "Balkanization, Resource Geopolitics, and International Diplomacy",
            "subtitle": "State creation decrees, blockade strategy, and Cold War alignments (1967–1970)",
            "order": 3,
            "paths": [
                r"BIAFRA\BALKANIZATION.docx",
            ],
        },
    ],
    "africa": [
        {
            "slug": "africa-overview",
            "title": "Overview: Pre-Colonial African Civilizations, States, and Trade Networks",
            "subtitle": "From Igbo-Ukwu and Nok to classical continental empires and governance systems",
            "order": 0,
            "paths": [
                r"AFRICA\PRE COLONIAL AFRICA.docx",
                r"AFRICA\PRECOLONIAL AFRICAN STATES.docx",
            ],
        },
    ],
    "arabs": [
        {
            "slug": "arabs-overview",
            "title": "Overview: Pre-Islamic Arabia, Rise of Islam, and Afro-Arab Encounters",
            "subtitle": "Historical evolution, trans-Saharan networks, and Mediterranean/African contacts",
            "order": 0,
            "paths": [
                r"ARAB\PRE ISLAM & EVOLUTION.docx",
                r"ARAB\ARABS & ISLAM.docx",
                r"ARAB\ARAB CONQUEST &JIHAD IN AFRICA.docx",
                r"ARAB\JIHAD IN EUROPE.docx",
            ],
        },
    ],
    "europe": [
        {
            "slug": "europe-overview",
            "title": "Overview: European Empires, Byzantine Heritage, and African Encounters",
            "subtitle": "From Byzantium and the Ottoman frontier to modern European diaspora archives",
            "order": 0,
            "paths": [
                r"EUROPE\BYZANTINE EMPIRE.docx",
                r"EUROPE\OTTOMAN EMPIRE.docx",
                r"EUROPE\TURKEY, CHRISTIANITY TO ISLAM.docx",
            ],
        },
    ],
}


class Command(BaseCommand):
    help = "Populate remaining Nkomigbo subject hubs from I:\\NKOMIGBO_FILES into the Overview + 4 Core Pages format."

    def handle(self, *args, **options):
        for slug, chapters in HUB_CONFIGS.items():
            subj = Subject.objects.get(slug=slug)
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
                    self.stdout.write(self.style.WARNING(f"No readable files for {slug}/{ch['slug']}"))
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
            subj.page_count = Page.objects.filter(subject=subj, is_published=True).count()
            subj.save(update_fields=["page_count"])
            self.stdout.write(self.style.SUCCESS(f"[{slug:10s}] -> {subj.page_count} pages"))

        self.stdout.write(
            self.style.SUCCESS(f"All hubs synced! Total published pages across Nkomigbo: {Page.objects.filter(is_published=True).count()}.")
        )
