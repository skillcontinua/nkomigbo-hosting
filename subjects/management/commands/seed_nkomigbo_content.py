# C:\hosting\nkomigbo_hosting\subjects\management\commands\seed_nkomigbo_content.py
from django.core.management.base import BaseCommand
from subjects.models import Subject, Page
from core.views import SUBJECTS_22
from .seed_data import ENRICHED_PAGES

ENRICHED_PAGES = {
    "slavery": [
                {
                    "slug": "transatlantic-era-and-bight-of-biafra",
                    "title": "The Bight of Biafra and the Transatlantic Slave Trade",
                    "subtitle": "Ports of Bonny, Elem Kalabari, and Old Calabar (1650–1840)",
                    "order": 1,
                    "sources": "Nwokeji, G. Ugo (2010), The Slave Trade and Culture in the Bight of Biafra; Dike, K. O. (1956), Trade and Politics in the Niger Delta.",
                    "content": """<h2>1. Geographic and Commercial Scope</h2>
        <p>Between the late seventeenth and early nineteenth centuries, the ports of the Bight of Biafra—principally Bonny (Ibani), Elem Kalabari, and Old Calabar—became major embarkation points for captives drawn from the Igbo hinterland. Unlike centralized coastal kingdoms elsewhere in West Africa, trade in the Igbo interior operated through decentralized commercial networks, riverine canoe houses, and oracle-mediated judicial corridors.</p>
        <h2>2. Inland Trade Corridors and Arochukwu Networks</h2>
        <p>Long-distance merchants from Arochukwu established allied settlements (<em>ndi Aro</em>) across Nri, Awka, Udi, Bende, and Uzuakoli. Major inland fairs at Bende and Uzuakoli regulated credit, currency exchange (manillas, cowries, brass rods), and long-distance caravan security.</p>
        <h2>3. Demographic and Social Impact on the Hinterland</h2>
        <ul>
          <li><b>Settlement Fortification:</b> Communities constructed defensive earthworks (<em>mgbụba</em>), sunken pathways, and watchtowers around village clusters.</li>
          <li><b>Diaspora Preservation:</b> Igbo captives carried naming traditions, musical structures, and lunar-week reckoning into Virginia, Jamaica, Barbados, Cuba, and Haiti.</li>
        </ul>""",
                },
                {
                    "slug": "osu-caste-system-historical-origins-and-abolition",
                    "title": "The Osu System: Origins, Ritual Status, and Abolition Struggles",
                    "subtitle": "Understanding shrine consecration versus freeborn (Diala) status in Igbo social history",
                    "order": 2,
                    "sources": "Igwebuike, R. (1986); Eastern Region of Nigeria Abolition of the Osu System Law (1956).",
                    "content": """<h2>1. Historical Origins</h2>
        <p>In pre-colonial Igbo communities, an <em>Osu</em> was a person consecrated to an <em>Alusi</em> (deity/shrine), either as an act of spiritual supplication during severe crisis or by seeking sanctuary within a shrine precinct. Once dedicated, the individual and their descendants were regarded as property of the deity rather than members of secular lineages (<em>Diala</em>).</p>
        <h2>2. Social Restrictions and 20th-Century Reform</h2>
        <p>Although protected from physical harm because they belonged to the shrine, <em>Osu</em> families faced marriage restrictions and exclusion from certain title societies. In 1956, the Eastern Region House of Assembly passed formal legislation abolishing the legal recognition of the <em>Osu</em> status, reinforced by ongoing cultural and religious reform across Igboland.</p>""",
                },
                {
                    "slug": "igbo-landing-and-diaspora-resistance",
                    "title": "Igbo Landing (1803) and Diaspora Resistance",
                    "subtitle": "St. Simons Island, Georgia, and the memory of collective defiance",
                    "order": 3,
                    "sources": "Gomez, M. A. (1998), Exchanging Our Country Marks; Georgia Historical Society Archives.",
                    "content": """<h2>1. Dunbar Creek, May 1803</h2>
        <p>In May 1803, seventy-five Igbo captives purchased in Savannah, Georgia, revolted aboard the schooner <em>York</em> while being transported to St. Simons Island. After grounding the vessel in Dunbar Creek, they marched ashore in unison into the marsh waters rather than submit to chattel enslavement.</p>
        <h2>2. Cultural Legacy in the Americas</h2>
        <p>Igbo Landing became a foundational site of African American and Gullah-Geechee oral history, inspiring literature, spirituals, and scholarship on Igbo concepts of sovereignty (<em>ịbụ onye nwe onwe ya</em>) and spiritual return.</p>""",
                },
            ],
    "culture": [
                {
                    "slug": "iri-ji-ohuru-new-yam-festival",
                    "title": "Iri Ji Ọhụrụ: The New Yam Festival and Agrarian Calendar",
                    "subtitle": "Thanksgiving to Chukwu, Ala, and Njọkụ Ji at the harvest turning point",
                    "order": 1,
                    "sources": "Afigbo, A. E. (1981), Ropes of Sand; Uchendu, V. C. (1965), The Igbo of Southeast Nigeria.",
                    "content": """<h2>1. Sacred Status of Yam (Ji)</h2>
        <p>Yam is the premier staple crop of Igbo civilization, governed by strict agricultural and ritual etiquette. Before <em>Iri Ji Ọhụrụ</em> (typically falling in Ọnwa Alọm Chi / Ọnwa Ilọ Mmụọ, August–September), old-season yams are cleared from barns and new yams may not be eaten publicly.</p>
        <h2>2. Ritual Sequence</h2>
        <ul>
          <li><b>Purification &amp; Thanksgiving:</b> Elders and priests of <em>Njọkụ Ji</em> offer roasted new yam, palm oil, and kola nut (<em>Ọjị</em>) to ancestors and <em>Ala</em> (the Earth).</li>
          <li><b>Communal Feast &amp; Wrestling:</b> Families host guests with pounded yam and rich soups while age grades stage <em>mgba</em> (traditional wrestling) and masquerade displays.</li>
        </ul>""",
                },
                {
                    "slug": "uli-body-and-mural-art-tradition",
                    "title": "Uli Art: Classical Igbo Linear Aesthetics and Symbolism",
                    "subtitle": "Botanical pigments, architectural wall murals, and the Nsukka art revival",
                    "order": 2,
                    "sources": "Willis, E. A. (1997), Uli Painting and the Igbo World View; Ottenberg, S. (1997).",
                    "content": """<h2>1. Aesthetic Philosophy</h2>
        <p><em>Uli</em> is a classical Igbo drawing and painting tradition executed primarily by women using indigo-black dye extracted from <em>Rothmannia</em> pods on skin, and earth pigments (white <em>nzu</em>, yellow <em>edo</em>, red <em>ufie</em>, charcoal) on compound walls and shrines.</p>
        <h2>2. Core Motifs</h2>
        <p>Uli compositions prize negative space, rhythmic line balance, and abstract natural motifs—such as <em>agwọlagwọ</em> (spiral/python), <em>ọnwa</em> (crescent moon), <em>akpị</em> (scorpion), and <em>kpa-kpa</em> (star patterns).</p>""",
                },
                {
                    "slug": "mmanwu-masquerade-theatre-and-cosmology",
                    "title": "Mmọnwụ: Masquerade Theatre, Law, and Ancestral Presence",
                    "subtitle": "From towering Ijele to night spirits (Ayaka) and civic enforcement",
                    "order": 3,
                    "sources": "Onyeneke, A. O. (1987), The Dead Among the Living: Masquerades in Igbo Society.",
                    "content": """<h2>1. Ontological Meaning</h2>
        <p>In Igbo thought, <em>Mmọnwụ</em> is not mere costume; it is the visible manifestation of ancestral spirits returning to commune with, entertain, and discipline the living community.</p>
        <h2>2. Major Typologies</h2>
        <ul>
          <li><b>Ijele:</b> The monumental royal masquerade of Anambra, carrying miniature tableaux of village life, cosmology, and animals.</li>
          <li><b>Agaba &amp; Mgbedike:</b> Youthful, athletic masquerades embodying courage, agility, and artistic carving.</li>
          <li><b>Onyekulufa &amp; Ayaka:</b> Nocturnal vocal masquerades that deliver moral commentary and settle community disputes through poetic satire.</li>
        </ul>""",
                },
            ],
            "people": [
                {
                    "slug": "igbo-homeland-geography-and-subgroups",
                    "title": "Ndị Igbo: Homeland Geography, Ecological Zones, and Sub-Groups",
                    "subtitle": "From the Anambra-Nsukka escarpment to the Niger Delta riverine communities",
                    "order": 1,
                    "sources": "Forde, D. &amp; Jones, G. I. (1950), The Ibo and Ibibio-Speaking Peoples of South-Eastern Nigeria; Onwuejeogwu, M. A. (1981).",
                    "content": """<h2>1. Heartland and Ecological Diversity</h2>
        <p>Ndị Igbo inhabit the forest-savanna transition and lower Niger basin of southeastern Nigeria, spanning Abia, Anambra, Ebonyi, Enugu, and Imo states alongside major Igbo-speaking communities in Delta (Anioma), Rivers (Ikwerre, Etche, Ekpeye, Ogba, Ndoni), and borderland zones.</p>
        <h2>2. Five Broad Cultural-Ecological Clusters</h2>
        <ul>
          <li><b>Northern Igbo (Nri-Awka, Nsukka, Udi):</b> Cradle of Nri ritual hegemony, ironworking, and bronze casting.</li>
          <li><b>Southern Igbo (Owerri, Ngwa, Mbaise, Isuama):</b> High population density, Mbari architectural art, and vibrant market federations.</li>
          <li><b>Western Igbo (Anioma):</b> West of the Niger, blending core Igbo institutions with Benin-riverine historical interactions.</li>
          <li><b>Eastern / Cross River Igbo (Arochukwu, Ohafia, Abiriba, Edda, Afikpo):</b> Matrilineal-double descent structures, age-grade military traditions, and long-distance commerce.</li>
          <li><b>Riverine Igbo (Onitsha, Ogbaru, Oguta, Aboh):</b> Niger waterway trade hubs and royal canoe houses.</li>
        </ul>""",
                },
                {
                    "slug": "igbo-enwe-eze-republicanism-and-communalism",
                    "title": "Igbo Enwe Eze: Decentralized Republicanism and Social Ethos",
                    "subtitle": "Balancing individual achievement (Ikenga) with collective consensus (Ọha na Eze)",
                    "order": 2,
                    "sources": "Nzimiro, I. (1972), Studies in Ibo Political Systems; Achebe, C. (1983).",
                    "content": """<h2>1. Consensus Over Autocracy</h2>
        <p>The maxim <em>Igbo enwe eze</em> ("the Igbo have no king") expresses a deep political philosophy: legitimate authority arises from open assembly (<em>Ọha</em>), moral persuasion, and shared accountability rather than unchecked royal absolutism.</p>
        <h2>2. Complementary Forces: Chi and Umunna</h2>
        <p>Igbo personhood balances individual enterprise—symbolized by <em>Ikenga</em> (the right hand of personal achievement)—with kinship solidarity (<em>Umunna</em> and <em>Umuada</em>), ensuring that individual wealth is validated through community service.</p>""",
                },
            ],
    "tradition": [
                {
                    "slug": "oji-igbo-kola-nut-protocol-and-blessing",
                    "title": "Ọjị Igbo: Kola Nut Protocol, Divination of Lobes, and Blessing",
                    "subtitle": "Onye wetara ọjị wetara ndụ — Hospitality, peace, and ancestral communion",
                    "order": 1,
                    "sources": "Uchendu, V. C. (1964), Kola Hospitality and Igbo Lineage Structure.",
                    "content": """<h2>1. Sacred Primacy of Ọjị</h2>
        <p>Every formal gathering, dispute resolution, marriage negotiation, or morning prayer in Igboland begins with the presentation, blessing (<em>ịgọ ọjị</em>), and breaking of the indigenous kola nut (<em>Cola acuminata</em>). As the proverb states, <em>Ọjị anaghị anụ bekee</em> ("Kola nut does not understand English")—its blessing is spoken in Igbo.</p>
        <h2>2. Meaning of the Cotyledons (Lobes)</h2>
        <ul>
          <li><b>2 Lobes (Ọjị Ogbi):</b> Considered mute; traditionally not shared in formal assembly.</li>
          <li><b>3 Lobes (Ọjị Ikenga):</b> Kola of valor, strength, and achievement.</li>
          <li><b>4 Lobes (Ọjị Udo na Ngọzi):</b> Symbolizes the four market days (Eke, Orie, Afo, Nkwo), peace, and completeness.</li>
          <li><b>5 Lobes (Ọjị Ụba na Ọmụmụ):</b> Signifies abundance, wealth, and fertility.</li>
          <li><b>6 Lobes (Ọjị Ndị Mmụọ na Ndị Mmadụ):</b> Communion between ancestors and the living.</li>
        </ul>""",
                },
                {
                    "slug": "ozo-title-institution-and-moral-authority",
                    "title": "The Ọzọ Title Institution: Integrity, Purity, and Elder Statesmanship",
                    "subtitle": "Criteria, initiation rites, and judicial duties of Nze na Ọzọ",
                    "order": 2,
                    "sources": "Onwuejeogwu, M. A. (1981), An Igbo Civilization: Nri Kingdom &amp; Hegemony.",
                    "content": """<h2>1. Moral Foundation</h2>
        <p>Membership in <em>Nze na Ọzọ</em> represents one of the highest moral and civic honors in Igbo society. A candidate must demonstrate transparent wealth earned without theft or bloodshed, unblemished character, and unanimous endorsement by their <em>Umunna</em>.</p>
        <h2>2. Insignia and Responsibilities</h2>
        <p>Initiates receive the <em>ọfọ</em> (staff of truth and justice), anklets (<em>nza</em>), red cap (<em>okpu mmee</em>), and eagle feather (<em>abụba ugo</em>). An <em>Ọzọ</em> titleholder is forbidden from telling lies, taking bribes, or falsifying land boundaries.</p>""",
                },
                {
                    "slug": "umunna-umuada-and-ogbo-governance",
                    "title": "Umunna, Umuada, and Ọgbọ (Age Grades): Pillars of Village Democracy",
                    "subtitle": "How patrilineages, daughters of the lineage, and age sets govern without a standing army",
                    "order": 3,
                    "sources": "Amadiume, I. (1987), Male Daughters, Female Husbands; Isichei, E. (1976), A History of the Igbo People.",
                    "content": """<h2>1. Tripartite Civic Architecture</h2>
        <ul>
          <li><b>Umunna (Patrilineal Assembly):</b> Deliberates on land tenure, lineage welfare, and external diplomacy through consensus.</li>
          <li><b>Umuada (Daughters of the Lineage):</b> Possesses supreme moral authority to arbitrate intractable family disputes, sanction abusive husbands, and oversee funeral rites.</li>
          <li><b>Ọgbọ / Otu Ebiri (Age Grades):</b> Organizes cohorts born within 3–5 year spans to execute public works, security, sanitation, and mutual aid.</li>
        </ul>""",
                },
            ],
    "persons": [
                {
                    "slug": "olaudah-equiano-and-early-igbo-autobiography",
                    "title": "Olaudah Equiano (1745–1797): Witness to 18th-Century Igbo Society",
                    "subtitle": "The Interesting Narrative and the global abolitionist movement",
                    "order": 1,
                    "sources": "Equiano, O. (1789), The Interesting Narrative of the Life of Olaudah Equiano, or Gustavus Vassa, the African.",
                    "content": """<h2>1. Early Life in Essaka</h2>
        <p>Born in the Igbo province of Essaka around 1745, Olaudah Equiano recorded detailed firsthand descriptions of Igbo judicial assemblies, music, architecture, sanitation, and calendar customs before being kidnapped at age eleven.</p>
        <h2>2. Abolitionist Statesman</h2>
        <p>After purchasing his freedom in 1766, Equiano became a leading voice in London's abolitionist movement. His 1789 autobiography went through nine editions in his lifetime and remains a foundational primary text of African and world literature.</p>""",
                },
                {
                    "slug": "ja-ja-of-opobo-and-palm-oil-sovereignty",
                    "title": "King Jaja of Opobo (1821–1891): Merchant-King and Anti-Imperial Strategist",
                    "subtitle": "From Amaigbo to sovereign control of the Eastern Niger Delta palm oil trade",
                    "order": 2,
                    "sources": "Dike, K. O. (1956); Cookey, S. J. S. (1974), King Jaja of the Niger Delta.",
                    "content": """<h2>1. Rise Through the Canoe House System</h2>
        <p>Born Mbanaso Okwaraozurumba in Amaigbo (Imo), Jaja rose from servitude in Bonny's Anna Pepple House through extraordinary commercial acumen to become its head, later founding the independent kingdom of Opobo in 1869.</p>
        <h2>2. Resistance to British Monopoly</h2>
        <p>Jaja controlled direct palm oil exports to Liverpool and refused British demands to surrender hinterland trade tariffs, leading to his deceptive arrest and exile to St. Vincent in 1887.</p>""",
                },
                {
                    "slug": "chinua-achebe-and-igbo-literary-renaissance",
                    "title": "Chinua Achebe (1930–2013): Restoring the Dignity of African Storytelling",
                    "subtitle": "Things Fall Apart, Arrow of God, and Igbo proverbial philosophy in world letters",
                    "order": 3,
                    "sources": "Achebe, C. (1958), Things Fall Apart; Achebe, C. (1964), Arrow of God.",
                    "content": """<h2>1. Literary Architecture</h2>
        <p>Born in Ogidi, Anambra, Chinua Achebe transformed modern world literature by infusing English prose with the cadence of Igbo proverbs, rhetorical assembly speech, and the moral complexity of <em>Odinala</em> encountering colonial disruption.</p>
        <h2>2. Enduring Principle</h2>
        <p>Achebe's guiding proverb—<em>"Until the lions have their own historians, the history of the hunt will always glorify the hunter"</em>—continues to animate Nkomigbo's mission of primary-source documentation.</p>""",
                },
            ],
    "struggles": [
                {
                    "slug": "ekumeku-movement-western-igbo-resistance",
                    "title": "The Ekumeku Movement (1883–1914): Three Decades of Anti-Colonial Guerrilla Defense",
                    "subtitle": "Secret night-society coordination across Anioma against the Royal Niger Company",
                    "order": 1,
                    "sources": "Igbafe, P. A. (1971), Western Ibo Society and Its Resistance to British Rule: The Ekumeku Movement 1898–1911.",
                    "content": """<h2>1. Decentralized Guerrilla Strategy</h2>
        <p>Meaning "the silent wind" or "that which cannot be spoken," the <em>Ekumeku</em> united young men across Asaba, Ibusa, Ogwashi-Uku, Onicha-Olona, and neighboring towns to resist Royal Niger Company treaties and forced labor.</p>
        <h2>2. Significance</h2>
        <p>Operating without a single exposed headquarters, Ekumeku sustained coordinated resistance for over thirty years until 1914.</p>""",
                },
                {
                    "slug": "ogu-umunwanyi-1929-womens-war",
                    "title": "Ọgụ Ụmụnwanyị (1929): The Igbo Women's War Against Warrant Chief Taxation",
                    "subtitle": "Oloko, Aba, Owerri, and Opobo — Mass mobilization led by Nwanyeruwa and market networks",
                    "order": 2,
                    "sources": "Van Allen, J. (1972), 'Sitting on a Man': Colonialism and the Lost Political Institutions of Igbo Women; Afigbo, A. E. (1972).",
                    "content": """<h2>1. Spark at Oloko (November 1929)</h2>
        <p>When colonial Warrant Chief Okugo attempted to count women and domestic livestock in Oloko (near Umuahia) to impose direct taxation during the global depression, Nwanyeruwa alerted women's market networks across Owerri and Calabar provinces.</p>
        <h2>2. Traditional Sanctions at Scale</h2>
        <p>Tens of thousands of women employed traditional collective protest (<em>ịwụ</em> / "sitting on a man"), forcing the resignation of Warrant Chiefs and compelling the British administration to dismantle the Warrant Chief system.</p>""",
                },
                {
                    "slug": "iva-valley-coal-miners-strike-1949",
                    "title": "The Enugu Iva Valley Colliery Strike and Shooting (November 18, 1949)",
                    "subtitle": "Labor solidarity and a turning point in Nigerian anti-colonial nationalism",
                    "order": 3,
                    "sources": "Akpala, A. (1965), The Background of the Enugu Colliery Shooting Incident in 1949.",
                    "content": """<h2>1. Industrial Dispute</h2>
        <p>Coal miners at Enugu's Iva Valley staged a go-slow strike demanding arrears owed for hewing coal. On November 18, 1949, colonial police opened fire on unarmed miners at the mine entrance, killing twenty-one workers and wounding fifty-one.</p>
        <h2>2. National Awakening</h2>
        <p>The tragedy united labor unions and nationalist movements across Nigeria, accelerating the constitutional push toward independence.</p>""",
                },
            ],
    "language1": [
                {
                    "slug": "onu-ogugu-igbo-counting-and-vigecimal-mathematics",
                    "title": "Ọnụ Ọgụgụ: Traditional Igbo Counting, Base-20 Arithmetic, and Record Keeping",
                    "subtitle": "Otu, Iri, Ogu (20), Nnu (400), and tally systems in commerce and calendar reckoning",
                    "order": 2,
                    "sources": "Zaslavsky, C. (1973), Africa Counts: Number and Pattern in African Cultures.",
                    "content": """<h2>1. Vigesimal (Base-20) Architecture</h2>
        <p>Classical Igbo numeration builds on <b>10 (<em>Iri</em>)</b>, <b>20 (<em>Ogu</em>)</b>, and <b>400 (<em>Nnu</em> = 20 × 20)</b>, allowing rapid mental grouping of cowries, yams, and market days without positional zeros:</p>
        <ul>
          <li><b>1–10:</b> Otu, Abụọ, Atọ, Anọ, Ise, Isii, Asaa, Asatọ, Itoolu, Iri.</li>
          <li><b>20 &amp; 40:</b> Ogu (20), Ogu abụọ (40).</li>
          <li><b>400 &amp; 8,000:</b> Nnu (400), Nnu iri abụọ (8,000).</li>
        </ul>
        <h2>2. Record Keeping and Adaptive Modernization</h2>
        <p>Merchants tracked debts with knotted cords, chalk tally strokes (<em>nzu</em>), and cowrie bundles. Modern decimal adaptations (<em>Narị</em> = 100, <em>Puku</em> = 1,000, <em>Nde</em> = 1,000,000) standardized Igbo arithmetic for contemporary banking and education while preserving <em>Ogu</em> in proverb and ritual speech.</p>""",
                },
            ],
    "belief": [
                {
                    "slug": "belief-systems-overview",
                    "title": "Belief Systems: An Expository Narrative and Comparative Map",
                    "subtitle": "From the nature of belief to monotheism, pantheism, panentheism, nonbelief, and Igbo cosmology",
                    "order": 0,
                    "sources": "Schwitzgebel, E. (2019), 'Belief', Stanford Encyclopedia of Philosophy; Culp, J. (2017), 'Panentheism', SEP; Mbiti, J. S. (1969); Idowu, E. B. (1973), African Traditional Religion; Metuh, E. I. (1981), God and Man in African Religion.",
                    "content": """<article class="nk-belief-article" style="line-height:1.78;color:#1e293b;font-family:'Segoe UI',system-ui,-apple-system,sans-serif;max-width:960px;margin:0 auto">

          <!-- HERO BANNER WITH LOGO / EMBLEM -->
          <div style="background:linear-gradient(135deg,#07362a 0%,#0a4a3a 60%,#166534 100%);color:#fff;padding:30px 28px;border-radius:18px;margin-bottom:26px;display:flex;align-items:center;gap:22px;flex-wrap:wrap;box-shadow:0 12px 28px rgba(10,74,58,0.16)">
            <div style="width:76px;height:76px;flex-shrink:0;background:rgba(255,255,255,0.12);border:2px solid #fde047;border-radius:50%;display:flex;align-items:center;justify-content:center">
              <svg width="44" height="44" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Nkomigbo Belief Emblem">
                <circle cx="32" cy="32" r="26" stroke="#fde047" stroke-width="2.5"/>
                <circle cx="32" cy="32" r="14" stroke="#ffffff" stroke-width="2" stroke-dasharray="4 3"/>
                <circle cx="32" cy="32" r="5" fill="#fde047"/>
                <path d="M32 6V18M32 46V58M6 32H18M46 32H58" stroke="#fde047" stroke-width="2.5" stroke-linecap="round"/>
              </svg>
            </div>
            <div style="flex:1;min-width:240px">
              <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.1em;color:#fef08a;font-weight:800;margin-bottom:6px">Nkomigbo Reference Series &bull; Belief</div>
              <h1 style="margin:0 0 8px 0;font-size:1.75rem;font-weight:900;color:#fff;line-height:1.25">Belief Systems: An Expository Narrative</h1>
              <p style="margin:0;color:rgba(255,255,255,0.92);font-size:0.98rem">A balanced, comparative guide to how humanity conceives ultimate reality&mdash;from classical theism and nonbelief to Igbo cosmology.</p>
            </div>
          </div>

          <!-- QUICK NAVIGATION / NUMBERED OUTLINE -->
          <nav style="background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:14px;padding:18px 22px;margin-bottom:32px">
            <strong style="color:#0a4a3a;font-size:0.9rem;text-transform:uppercase;letter-spacing:0.06em;display:block;margin-bottom:12px">&#128209; Chapter Outline</strong>
            <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px 24px;font-size:0.9rem">
              <div>
                <a href="#s1" style="color:#0a4a3a;font-weight:800;text-decoration:none">1. The Nature of Belief</a>
                <div style="padding-left:16px;font-size:0.84rem;color:#475569;margin-top:3px">
                  <a href="#s1-1" style="color:#475569;text-decoration:none;display:block">1.1 Five Core Features of Beliefs</a>
                  <a href="#s1-2" style="color:#475569;text-decoration:none;display:block">1.2 Two Axes of Belief Systems</a>
                </div>
              </div>
              <div>
                <a href="#s2" style="color:#0a4a3a;font-weight:800;text-decoration:none">2. The Spectrum of Theism</a>
                <div style="padding-left:16px;font-size:0.84rem;color:#475569;margin-top:3px">
                  <a href="#s2-1" style="color:#475569;text-decoration:none;display:block">2.1 Monotheism</a>
                  <a href="#s2-2" style="color:#475569;text-decoration:none;display:block">2.2 Classical Theism</a>
                  <a href="#s2-3" style="color:#475569;text-decoration:none;display:block">2.3 Henotheism and Monolatry</a>
                  <a href="#s2-4" style="color:#475569;text-decoration:none;display:block">2.4 Polytheism</a>
                  <a href="#s2-5" style="color:#475569;text-decoration:none;display:block">2.5 Pantheism</a>
                  <a href="#s2-6" style="color:#475569;text-decoration:none;display:block">2.6 Panentheism</a>
                </div>
              </div>
              <div>
                <a href="#s3" style="color:#0a4a3a;font-weight:800;text-decoration:none">3. Beyond the Theistic Spectrum</a>
                <div style="padding-left:16px;font-size:0.84rem;color:#475569;margin-top:3px">
                  <a href="#s3-1" style="color:#475569;text-decoration:none;display:block">3.1 Dualism</a>
                  <a href="#s3-2" style="color:#475569;text-decoration:none;display:block">3.2 Deism</a>
                  <a href="#s3-3" style="color:#475569;text-decoration:none;display:block">3.3 Atheism and Nonbelief</a>
                  <a href="#s3-4" style="color:#475569;text-decoration:none;display:block">3.4 Agnosticism &amp; Related Stances</a>
                </div>
              </div>
              <div>
                <a href="#s4" style="color:#0a4a3a;font-weight:800;text-decoration:none">4. Comparative Overview Matrix</a>
                <div style="margin-top:6px"><a href="#s5" style="color:#0a4a3a;font-weight:800;text-decoration:none">5. Where Igbo Cosmology Sits</a></div>
                <div style="padding-left:16px;font-size:0.84rem;color:#475569;margin-top:3px">
                  <a href="#s5-1" style="color:#475569;text-decoration:none;display:block">5.1 Chukwu / Chineke</a>
                  <a href="#s5-2" style="color:#475569;text-decoration:none;display:block">5.2 Personal Chi</a>
                  <a href="#s5-3" style="color:#475569;text-decoration:none;display:block">5.3 Alusi &amp; Nd&#7883; Ich&#7883;e</a>
                </div>
                <div style="margin-top:6px"><a href="#s6" style="color:#0a4a3a;font-weight:800;text-decoration:none">6. Conclusion: Existential Orientations</a></div>
              </div>
            </div>
          </nav>

          <!-- ==================== 1 ==================== -->
          <h2 id="s1" style="background:#ecfdf5;border-left:6px solid #0a4a3a;padding:12px 18px;border-radius:8px;margin:36px 0 16px 0;color:#0a4a3a;font-size:1.35rem;font-weight:800;display:flex;align-items:center;gap:12px;flex-wrap:wrap">
            <span style="background:#0a4a3a;color:#fde047;font-size:0.9rem;min-width:34px;text-align:center;padding:3px 10px;border-radius:8px;font-weight:900">1</span>
            <span>The Nature of Belief</span>
          </h2>
          <p>To believe something, in the standard philosophical sense, is to take it to be the case or regard it as true. This minimal definition deliberately strips away the intensity or certainty that everyday speech often attaches to the word <em>&ldquo;belief.&rdquo;</em> On this account, belief is not necessarily conscious, reflective, or deeply held; it is simply the cognitive stance of a rational agent toward a proposition.</p>

          <div id="s1-1" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 10px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">1.1</span>
              <span>Five Core Features of Beliefs</span>
            </h3>
            <ul style="margin:0;padding-left:20px">
              <li style="margin-bottom:5px"><strong>Involuntary:</strong> Not normally switched on or off by direct willpower.</li>
              <li style="margin-bottom:5px"><strong>Truth-aimed:</strong> Oriented toward representing reality accurately.</li>
              <li style="margin-bottom:5px"><strong>Evidence-sensitive:</strong> Shaped and revised by experience, testimony, and reason.</li>
              <li style="margin-bottom:5px"><strong>Coherence-seeking:</strong> Subject to an ideal of internal consistency.</li>
              <li><strong>Degree-graded:</strong> Held weakly or strongly on a spectrum of confidence&mdash;not merely binary.</li>
            </ul>
          </div>

          <div id="s1-2" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 10px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">1.2</span>
              <span>Two Axes of Belief Systems</span>
            </h3>
            <p style="margin:0 0 8px 0">A <strong>belief system</strong> is an integrated, evidence-sensitive, degree-graded cognitive structure through which an agent navigates reality. In religion and metaphysics, belief systems organize answers about ultimate reality along two primary axes:</p>
            <ol style="padding-left:22px;margin:0">
              <li style="margin-bottom:5px"><strong>The number and nature</strong> of divine entities.</li>
              <li><strong>The relationship</strong> between the divine and the cosmos.</li>
            </ol>
          </div>

          <!-- INLINE SVG SPECTRUM DIAGRAM -->
          <figure style="margin:28px 0;background:#ffffff;border:1.5px solid #e2e8f0;border-radius:14px;padding:20px;text-align:center;box-shadow:0 4px 14px rgba(15,23,42,0.04)">
            <svg viewBox="0 0 760 220" width="100%" style="max-width:740px;height:auto" role="img" aria-label="Spectrum of Belief Systems Diagram">
              <defs>
                <linearGradient id="nkSpec" x1="0" y1="0" x2="1" y2="0">
                  <stop offset="0%" stop-color="#334155"/>
                  <stop offset="35%" stop-color="#0a4a3a"/>
                  <stop offset="68%" stop-color="#b45309"/>
                  <stop offset="100%" stop-color="#5b2c6f"/>
                </linearGradient>
              </defs>
              <text x="380" y="28" text-anchor="middle" font-size="16" font-weight="800" fill="#0a4a3a">The Conceptual Spectrum of Ultimate Reality</text>
              <rect x="40" y="88" width="680" height="16" rx="8" fill="url(#nkSpec)"/>
              <circle cx="80" cy="96" r="10" fill="#fff" stroke="#334155" stroke-width="3"/>
              <text x="80" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#334155">Atheism</text>
              <text x="80" y="132" text-anchor="middle" font-size="10.5" fill="#64748b">Nature alone</text>
              <circle cx="195" cy="96" r="10" fill="#fff" stroke="#475569" stroke-width="3"/>
              <text x="195" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#475569">Agnosticism</text>
              <text x="195" y="132" text-anchor="middle" font-size="10.5" fill="#64748b">Unknown</text>
              <circle cx="315" cy="96" r="10" fill="#fff" stroke="#0f766e" stroke-width="3"/>
              <text x="315" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0f766e">Deism</text>
              <text x="315" y="132" text-anchor="middle" font-size="10.5" fill="#64748b">Transcendent</text>
              <text x="315" y="146" text-anchor="middle" font-size="10.5" fill="#64748b">only</text>
              <circle cx="440" cy="96" r="10" fill="#fff" stroke="#0a4a3a" stroke-width="3"/>
              <text x="440" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0a4a3a">Theism</text>
              <text x="440" y="132" text-anchor="middle" font-size="10.5" fill="#64748b">Transcendent</text>
              <text x="440" y="146" text-anchor="middle" font-size="10.5" fill="#64748b">+ Active</text>
              <circle cx="565" cy="96" r="10" fill="#fff" stroke="#b45309" stroke-width="3"/>
              <text x="565" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">Panentheism</text>
              <text x="565" y="132" text-anchor="middle" font-size="10.5" fill="#64748b">Cosmos in God</text>
              <circle cx="680" cy="96" r="10" fill="#fff" stroke="#5b2c6f" stroke-width="3"/>
              <text x="680" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#5b2c6f">Pantheism</text>
              <text x="680" y="132" text-anchor="middle" font-size="10.5" fill="#64748b">All is God</text>
              <line x1="40" y1="184" x2="720" y2="184" stroke="#cbd5e1" stroke-width="1.5"/>
              <text x="80" y="204" text-anchor="middle" font-size="11" fill="#475569">&larr; Natural Immanence Only</text>
              <text x="380" y="204" text-anchor="middle" font-size="11" fill="#0a4a3a">Distinct Personal Ground</text>
              <text x="660" y="204" text-anchor="middle" font-size="11" fill="#5b2c6f">Total Divine Immanence &rarr;</text>
            </svg>
            <figcaption style="font-size:0.86rem;color:#64748b;margin-top:8px"><strong>Figure 1:</strong> How major metaphysical positions arrange themselves between natural sufficiency, divine transcendence, and total immanence.</figcaption>
          </figure>

          <!-- ==================== 2 ==================== -->
          <h2 id="s2" style="background:#ecfdf5;border-left:6px solid #0a4a3a;padding:12px 18px;border-radius:8px;margin:38px 0 18px 0;color:#0a4a3a;font-size:1.35rem;font-weight:800;display:flex;align-items:center;gap:12px;flex-wrap:wrap">
            <span style="background:#0a4a3a;color:#fde047;font-size:0.9rem;min-width:34px;text-align:center;padding:3px 10px;border-radius:8px;font-weight:900">2</span>
            <span>The Spectrum of Theism</span>
          </h2>

          <div id="s2-1" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">2.1</span>
              <span>Monotheism</span>
            </h3>
            <p style="margin:0 0 8px 0"><strong>Monotheism</strong> is the belief in a single, exclusive deity who is personal, ultimate, and uniquely worthy of worship. Paradigmatic examples include Judaism, Christianity, and Islam, alongside ancient Egyptian Atenism and strands of Zoroastrianism.</p>
            <ul style="margin:0;padding-left:20px">
              <li style="margin-bottom:4px"><strong>Core strength:</strong> Unifies creation, providence, and moral law in one Ground.</li>
              <li><strong>Core tension:</strong> Generates the <strong>problem of evil</strong> in its sharpest form&mdash;if God is omnipotent and perfectly good, why does suffering persist?</li>
            </ul>
          </div>

          <div id="s2-2" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">2.2</span>
              <span>Classical Theism (Distinct from Broad Monotheism)</span>
            </h3>
            <p style="margin:0">In philosophical theology, <strong>theism</strong> often designates a more specific conception: a single, personal Ground of the universe who is <strong>both transcendent and immanent</strong>&mdash;sovereign over creation yet actively at work within it. It occupies a middle ground between <em>deism</em> (transcendence without active involvement) and <em>pantheism</em> (immanence without distinction).</p>
          </div>

          <div id="s2-3" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">2.3</span>
              <span>Henotheism and Monolatry</span>
            </h3>
            <p style="margin:0"><strong>Henotheism</strong> acknowledges one supreme deity alongside a plurality of lesser spiritual powers, while <strong>monolatry</strong> permits belief that other deities exist while devoting exclusive worship to one. These categories are vital for understanding ancient Near Eastern traditions and many African indigenous cosmologies.</p>
          </div>

          <div id="s2-4" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">2.4</span>
              <span>Polytheism</span>
            </h3>
            <p style="margin:0 0 8px 0"><strong>Polytheism</strong> affirms a plurality of distinct gods, each with its own domain, personality, and sphere of influence&mdash;encompassing Greek, Roman, Mesopotamian, Norse, Celtic, Hindu, and Chinese folk traditions.</p>
            <ul style="margin:0;padding-left:20px">
              <li style="margin-bottom:4px"><strong>Core strength:</strong> Reflects the rich diversity of human experience (war and peace, fertility and famine) and diffuses the monotheistic problem of evil.</li>
              <li><strong>Core tension:</strong> <strong>Ultimacy</strong>&mdash;if each deity is limited by others, none is truly absolute.</li>
            </ul>
          </div>

          <div id="s2-5" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">2.5</span>
              <span>Pantheism</span>
            </h3>
            <p style="margin:0"><strong>Pantheism</strong> (from Greek <em>pan</em>, &ldquo;all,&rdquo; and <em>theos</em>, &ldquo;God&rdquo;) teaches that God and Nature are identical. Articulated rigorously by Baruch Spinoza&mdash;and echoed in the Upanishads, Daoist metaphysics, and Stoicism&mdash;pantheism views mind and matter as different attributes of one infinite substance. Its central tension is <strong>moral distinction</strong>: if everything is divine, distinguishing good from evil becomes ontologically difficult.</p>
          </div>

          <div id="s2-6" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">2.6</span>
              <span>Panentheism</span>
            </h3>
            <p style="margin:0 0 10px 0"><strong>Panentheism</strong> (<em>pan</em> + <em>en</em> + <em>theos</em>, &ldquo;all-in-God&rdquo;) sits deliberately between classical theism and pantheism. The cosmos exists <em>within</em> God, yet God is more than the cosmos.</p>
            <blockquote style="background:#fffbeb;border-left:4px solid #d4a017;padding:12px 18px;margin:12px 0;border-radius:8px;font-style:italic;color:#78350f;font-weight:500">
              &ldquo;The cosmos is in God as the winds move in space&mdash;present everywhere, yet not confining the space itself.&rdquo;
            </blockquote>
            <p style="margin:0">Found in the <em>Bhagavad-Gita</em>, Christian mysticism, Kabbalah, Sufism, and process theology, panentheism preserves both intimacy and transcendence while facing the challenge of defining &ldquo;inclusion&rdquo; with precision.</p>
          </div>

          <!-- ==================== 3 ==================== -->
          <h2 id="s3" style="background:#ecfdf5;border-left:6px solid #0a4a3a;padding:12px 18px;border-radius:8px;margin:38px 0 18px 0;color:#0a4a3a;font-size:1.35rem;font-weight:800;display:flex;align-items:center;gap:12px;flex-wrap:wrap">
            <span style="background:#0a4a3a;color:#fde047;font-size:0.9rem;min-width:34px;text-align:center;padding:3px 10px;border-radius:8px;font-weight:900">3</span>
            <span>Beyond the Theistic Spectrum</span>
          </h2>

          <div id="s3-1" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">3.1</span>
              <span>Dualism</span>
            </h3>
            <p style="margin:0">Posits two co-eternal, antagonistic principles&mdash;Good and Evil or Spirit and Matter (Zoroastrianism, Manichaeism, Gnosticism). <strong>Key cost:</strong> takes evil seriously as a positive force, though final redemption becomes harder to secure.</p>
          </div>

          <div id="s3-2" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">3.2</span>
              <span>Deism</span>
            </h3>
            <p style="margin:0">Affirms a Creator who designs the cosmos and sets natural laws in motion, then withdraws without miracles or special revelation. <strong>Historical role:</strong> flourished in the Enlightenment to harmonize order and science.</p>
          </div>

          <div id="s3-3" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">3.3</span>
              <span>Atheism and Nonbelief</span>
            </h3>
            <p style="margin:0">Rejects the existence of gods across diverse types: academic, activist, antitheist, non-theist, and ritual atheists. <strong>Positive claim:</strong> nature is sufficient to explain itself without a divine hypothesis.</p>
          </div>

          <div id="s3-4" style="margin:20px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 8px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">3.4</span>
              <span>Agnosticism and Related Stances</span>
            </h3>
            <p style="margin:0">A claim about the <em>limits of knowledge</em>: God&rsquo;s existence is unknown or unknowable. <strong>Related stances:</strong> <em>apatheism</em> (pragmatic indifference) and <em>ignosticism</em> (the term &ldquo;God&rdquo; requires clearer definition first).</p>
          </div>

          <!-- ==================== 4 ==================== -->
          <h2 id="s4" style="background:#ecfdf5;border-left:6px solid #0a4a3a;padding:12px 18px;border-radius:8px;margin:38px 0 16px 0;color:#0a4a3a;font-size:1.35rem;font-weight:800;display:flex;align-items:center;gap:12px;flex-wrap:wrap">
            <span style="background:#0a4a3a;color:#fde047;font-size:0.9rem;min-width:34px;text-align:center;padding:3px 10px;border-radius:8px;font-weight:900">4</span>
            <span>Comparative Overview Matrix</span>
          </h2>
          <p>The table below compares each belief system at a glance by its core claim, its chief philosophical insight, and the tension it must address:</p>
          <div style="overflow-x:auto;border-radius:10px;border:1px solid #cbd5e1;margin:16px 0 26px 0">
            <table style="width:100%;border-collapse:collapse;font-size:0.92rem">
              <thead>
                <tr style="background:#0a4a3a;color:#fff;text-align:left">
                  <th style="padding:11px 12px;border-bottom:2px solid #fde047">Position</th>
                  <th style="padding:11px 12px;border-bottom:2px solid #fde047">What Is Ultimate?</th>
                  <th style="padding:11px 12px;border-bottom:2px solid #fde047">Primary Insight</th>
                  <th style="padding:11px 12px;border-bottom:2px solid #fde047">Core Tension</th>
                </tr>
              </thead>
              <tbody>
                <tr><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0"><strong>Monotheism / Theism</strong></td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">One personal God</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Unity of truth &amp; moral order</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Problem of evil</td></tr>
                <tr style="background:#f8fafc"><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0"><strong>Henotheism</strong></td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">One supreme God over lesser powers</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Balances unity with mediation</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Boundary of devotion</td></tr>
                <tr><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0"><strong>Polytheism</strong></td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Many distinct deities</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Honors diversity of experience</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">No single absolute</td></tr>
                <tr style="background:#f8fafc"><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0"><strong>Pantheism</strong></td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">God = Nature / Reality</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Total sacredness of the cosmos</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Blurring good vs. evil</td></tr>
                <tr><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0"><strong>Panentheism</strong></td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Cosmos exists <em>in</em> God</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Transcendence + intimacy</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Defining &ldquo;inclusion&rdquo;</td></tr>
                <tr style="background:#f8fafc"><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0"><strong>Dualism</strong></td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Two opposing eternal forces</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Takes evil seriously</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Redemption &amp; unity</td></tr>
                <tr><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0"><strong>Deism</strong></td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Non-intervening Creator</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Reconciles order &amp; science</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Absence of providence</td></tr>
                <tr style="background:#f8fafc"><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0"><strong>Atheism</strong></td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Nature alone</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Natural sufficiency &amp; autonomy</td><td style="padding:9px 12px;border-bottom:1px solid #e2e8f0">Grounding objective meaning</td></tr>
                <tr><td style="padding:9px 12px"><strong>Agnosticism</strong></td><td style="padding:9px 12px">Unknown / unknowable</td><td style="padding:9px 12px">Epistemic humility</td><td style="padding:9px 12px">Inconclusive stance</td></tr>
              </tbody>
            </table>
          </div>

          <!-- ==================== 5 ==================== -->
          <h2 id="s5" style="background:#ecfdf5;border-left:6px solid #0a4a3a;padding:12px 18px;border-radius:8px;margin:38px 0 16px 0;color:#0a4a3a;font-size:1.35rem;font-weight:800;display:flex;align-items:center;gap:12px;flex-wrap:wrap">
            <span style="background:#0a4a3a;color:#fde047;font-size:0.9rem;min-width:34px;text-align:center;padding:3px 10px;border-radius:8px;font-weight:900">5</span>
            <span>Where Does Igbo Cosmology Sit on This Spectrum?</span>
          </h2>
          <p>Traditional Igbo worldview resists being forced neatly into European labels like &ldquo;polytheism&rdquo; or &ldquo;animism.&rdquo; Scholars such as E. Bolaji Idowu and Emefie Ikenga-Metuh describe it as a form of <strong>diffused monotheism</strong> or <strong>relational panentheism</strong>:</p>

          <figure style="margin:22px 0;background:#fffbeb;border:1.5px solid #fcd34d;border-radius:14px;padding:18px;text-align:center">
            <svg viewBox="0 0 600 260" width="100%" style="max-width:560px;height:auto" role="img" aria-label="Igbo Cosmological Concentric Diagram">
              <circle cx="300" cy="130" r="112" fill="#fef3c7" stroke="#d4a017" stroke-width="2.5"/>
              <text x="300" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#78350f">CHUKWU / CHINEKE (Supreme Source)</text>
              <circle cx="300" cy="138" r="76" fill="#ecfdf5" stroke="#0a4a3a" stroke-width="2"/>
              <text x="300" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0a4a3a">Alusi &amp; Nd&#7883; Ich&#7883;e (Mediating Forces)</text>
              <text x="300" y="100" text-anchor="middle" font-size="10.5" fill="#475569">Ala (Earth) &bull; Omenala &bull; Four Market Days</text>
              <circle cx="300" cy="154" r="38" fill="#0a4a3a"/>
              <text x="300" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#fde047">Personal Chi</text>
              <text x="300" y="166" text-anchor="middle" font-size="9.5" fill="#fff">Immanent Spark</text>
            </svg>
            <figcaption style="font-size:0.86rem;color:#78350f;margin-top:6px"><strong>Figure 2:</strong> Concentric model of Igbo cosmology&mdash;one ultimate Source (<em>Chukwu</em>), moral and ecological mediation (<em>Alusi &amp; Nd&#7883; Ich&#7883;e</em>), and the personal divine spark (<em>Chi</em>).</figcaption>
          </figure>

          <div id="s5-1" style="margin:18px 0 16px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 6px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">5.1</span>
              <span>Chukwu / Chineke (Supreme Source)</span>
            </h3>
            <p style="margin:0">One ultimate creative Ground&mdash;never represented by an idol or confined to a single shrine.</p>
          </div>

          <div id="s5-2" style="margin:18px 0 16px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 6px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">5.2</span>
              <span>Personal Chi (Immanent Spark)</span>
            </h3>
            <p style="margin:0">Every individual carries a unique divine portion, making the relationship with ultimate reality both deeply personal and co-creative (<em>Onye kwe, Chi ya ekwe</em>).</p>
          </div>

          <div id="s5-3" style="margin:18px 0 18px 18px;padding-left:16px;border-left:3px solid #a7f3d0">
            <h3 style="margin:0 0 6px 0;color:#0a4a3a;font-size:1.12rem;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span style="background:#d1fae5;color:#065f46;font-size:0.8rem;padding:2px 9px;border-radius:6px;font-weight:800">5.3</span>
              <span>Alusi &amp; Nd&#7883; Ich&#7883;e (Mediating Forces)</span>
            </h3>
            <p style="margin:0">Spiritual agents and honored ancestors govern ecological and moral domains under <em>Ala</em> (the Earth) and <em>Omenala</em>, echoing henotheistic mediation without displacing the supremacy of Chukwu.</p>
          </div>

          <!-- ==================== 6 ==================== -->
          <h2 id="s6" style="background:#ecfdf5;border-left:6px solid #0a4a3a;padding:12px 18px;border-radius:8px;margin:38px 0 16px 0;color:#0a4a3a;font-size:1.35rem;font-weight:800;display:flex;align-items:center;gap:12px;flex-wrap:wrap">
            <span style="background:#0a4a3a;color:#fde047;font-size:0.9rem;min-width:34px;text-align:center;padding:3px 10px;border-radius:8px;font-weight:900">6</span>
            <span>Conclusion: Belief Systems as Existential Orientations</span>
          </h2>
          <p>The spectrum of belief systems is not a ladder from error to truth, nor a progression from primitive to advanced. Each position is a lived existential posture:</p>

          <div style="background:#f8fafc;border:1.5px solid #e2e8f0;border-radius:12px;padding:16px 22px;margin:16px 0">
            <strong style="color:#0a4a3a;display:block;margin-bottom:8px">Summary of Existential Postures</strong>
            <ul style="margin:0;padding-left:20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:6px 18px">
              <li><strong>Monotheism:</strong> trust and submission.</li>
              <li><strong>Polytheism &amp; Henotheism:</strong> negotiation and balance.</li>
              <li><strong>Pantheism:</strong> identification and contemplation.</li>
              <li><strong>Panentheism:</strong> participation and communion.</li>
              <li><strong>Atheism:</strong> autonomy and human responsibility.</li>
            </ul>
          </div>

          <p>The philosophical task&mdash;and Nkomigbo&rsquo;s goal in this <strong>Belief</strong> section&mdash;is not to declare a hasty winner, but to understand the internal logic of each worldview, the insights it preserves, and the costs it incurs.</p>

        </article>""",
                },
            ],
    "christianity": [
                        {
                            "slug": "origins-scriptures-and-core-doctrine",
                            "title": "Origins, Canonical Scriptures, and Core Doctrines of Christianity",
                            "subtitle": "From 1st-century Judea to the Old and New Testaments and the Nicene Creed",
                            "order": 1,
                            "sources": "Pelikan, J. (1971), The Christian Tradition; Chadwick, H. (1967), The Early Church.",
                            "content": """<h2>1. Historical Origins</h2>
                <p>Christianity emerged in 1st-century CE Judea around the life, teachings, crucifixion, and resurrection of Jesus of Nazareth (<em>Yeshua</em>). Within three centuries, it spread across the Mediterranean, North Africa, Ethiopia (Aksum), and the Near East.</p>
                <h2>2. Canonical Scriptures</h2>
                <p>The Christian Bible pairs the Hebrew Scriptures (Old Testament) with the 27-book New Testament—comprising the four Gospels (Matthew, Mark, Luke, John), Acts of the Apostles, Epistles (notably Paul's letters), and the Book of Revelation.</p>
                <h2>3. Core Doctrinal Pillars</h2>
                <ul>
                  <li><b>Monotheism &amp; Trinity:</b> One God revealed as Father, Son (Logos incarnate), and Holy Spirit.</li>
                  <li><b>Grace &amp; Redemption:</b> Salvation through faith, repentance, and the reconciling work of Christ.</li>
                  <li><b>Ethical Core:</b> Love of God and neighbor, forgiveness, care for the vulnerable, and truth-telling.</li>
                </ul>""",
                        },
                        {
                            "slug": "christianity-in-igboland-cms-catholic-and-independent-churches",
                            "title": "Christianity in Igboland: CMS, Roman Catholic, and Indigenous Churches",
                            "subtitle": "From Onitsha (1857) to mass schooling, Union Igbo, and modern Pentecostalism",
                            "order": 2,
                            "sources": "Ekechi, F. K. (1972), Missionary Enterprise and Rivalry in Igboland 1857–1914; Kalu, O. (1996).",
                            "content": """<h2>1. Early Missionary Arrival</h2>
                <p>In July 1857, the Church Missionary Society (CMS) led by Samuel Ajayi Crowther and John Christopher Taylor established the first permanent Christian mission at Onitsha. In 1885, the Roman Catholic Holy Ghost Fathers (led by Fr. Joseph Lutz, and later Bishop Joseph Shanahan) followed, igniting widespread educational expansion.</p>
                <h2>2. Education and Linguistic Milestones</h2>
                <p>Mission schools trained early generations of Igbo educators, civil servants, and writers. The translation of the Bible into <em>Union Igbo</em> (1913) by Archdeacon T. J. Dennis and Igbo assistants became a landmark in written Igbo literature—though it also sparked ongoing debates over dialect representation.</p>
                <h2>3. Modern Denominational Landscape</h2>
                <p>Today, southeastern Nigeria hosts thriving Catholic, Anglican, Methodist, Presbyterian, Baptist, Aladura/African Initiated Churches (AICs), and contemporary Pentecostal ministries.</p>""",
                        },
                        {
                            "slug": "christian-liturgy-sacraments-and-moral-theology",
                            "title": "Liturgy, Sacraments, and Christian Moral Theology",
                            "subtitle": "Baptism, Eucharist, prayer disciplines, and social justice teachings",
                            "order": 3,
                            "sources": "Wainwright, G. (1980), Doxology; Catechism &amp; Ecumenical Liturgical Texts.",
                            "content": """<h2>1. Sacramental Life</h2>
                <p>Across Catholic, Orthodox, Anglican, and many Protestant traditions, sacraments serve as visible signs of invisible grace—principally <b>Baptism</b> (initiation) and the <b>Eucharist / Holy Communion</b> (remembrance and communion).</p>
                <h2>2. Moral and Civic Ethics</h2>
                <p>Christian ethics stresses human dignity (<em>imago Dei</em>), stewardship of creation, honesty in commerce, peacemaking, and charitable service—principles that frequently resonate with traditional Igbo norms of justice (<em>Ọfọ na Ogu</em>) and communal solidarity (<em>Umunna</em>).</p>""",
                        },
                        {
                            "slug": "christian-mysticism-and-contemplative-traditions",
                            "title": "Christian Mysticism and Contemplative Traditions",
                            "subtitle": "Desert Fathers, hesychasm, monasticism, and interior prayer",
                            "order": 4,
                            "sources": "McGinn, B. (1991), The Foundations of Mysticism; Underhill, E. (1911).",
                            "content": """<h2>1. The Desert Tradition</h2>
                <p>Beginning in 3rd- and 4th-century Egypt and Syria, the Desert Fathers and Mothers cultivated silence, simplicity, fasting, and unceasing prayer as pathways to inner clarity and humility.</p>
                <h2>2. Contemplative Heritage</h2>
                <p>From Eastern Orthodox hesychasm (the Jesus Prayer) to medieval Western mystics (Meister Eckhart, Julian of Norwich, Teresa of Ávila, John of the Cross), Christian mysticism emphasizes direct experiential awareness of divine presence beyond dogmatic formulas.</p>""",
                        },
                        {
                            "slug": "christianity-and-odinala-dialogue-and-inculturation",
                            "title": "Christianity and Odinala: Inculturation, Tensions, and Dialogue",
                            "subtitle": "Negotiating ancestor veneration, naming customs, kola nut blessing, and moral law",
                            "order": 5,
                            "sources": "Arinze, F. A. (1970); Metuh, E. I. (1981); Uzukwu, E. E. (1996).",
                            "content": """<h2>1. Historical Frictions</h2>
                <p>Early missionary policies often conflated Igbo cultural institutions—such as <em>Ọzọ</em> titles, <em>Mmọnwụ</em> masquerades, and <em>Iri Ji Ọhụrụ</em>—with idolatry, creating social tension within families and village assemblies.</p>
                <h2>2. Contemporary Inculturation</h2>
                <p>Modern African theologians increasingly distinguish between worship of the supreme God (<em>Chukwu</em>) and cultural civic practices—reclaiming Igbo proverbs, indigenous music, kola nut hospitality (<em>Ọjị</em>), and the ethical integrity of <em>Ọfọ na Ogu</em> inside Christian worship.</p>""",
                        },
                    ],

                    "islam": [
                        {
                            "slug": "origins-quran-and-five-pillars-of-islam",
                            "title": "Origins, the Qur'an, and the Five Pillars of Islam",
                            "subtitle": "7th-century Arabia, Tawhid (strict monotheism), and core devotional practice",
                            "order": 1,
                            "sources": "Nasr, S. H. (2002), The Heart of Islam; Armstrong, K. (2000), Islam: A Short History.",
                            "content": """<h2>1. Revelation and Core Principle</h2>
                <p>Islam began in 7th-century CE Arabia with the revelations received by Prophet Muhammad (610–632 CE), compiled in the <b>Qur'an</b>. Its foundational principle is <b>Tawhid</b>—the absolute oneness, transcendence, and mercy of God (<em>Allah</em>).</p>
                <h2>2. The Five Pillars (Arkan al-Islam)</h2>
                <ul>
                  <li><b>Shahada:</b> Declaration of faith in one God and Muhammad as His messenger.</li>
                  <li><b>Salah:</b> Five daily ritual prayers facing Mecca.</li>
                  <li><b>Zakat:</b> Obligatory almsgiving to support the poor and community welfare.</li>
                  <li><b>Sawm:</b> Fasting from dawn to sunset during the lunar month of Ramadan.</li>
                  <li><b>Hajj:</b> Pilgrimage to Mecca once in a lifetime for those able.</li>
                </ul>""",
                        },
                        {
                            "slug": "sunni-shia-and-sufi-traditions",
                            "title": "Sunni, Shia, and Sufi Traditions: Unity and Diversity in Islam",
                            "subtitle": "Legal schools (madhhabs), leadership lineage, and Islamic mysticism (Tasawwuf)",
                            "order": 2,
                            "sources": "Hourani, A. (1991), A History of the Arab Peoples; Schimmel, A. (1975), Mystical Dimensions of Islam.",
                            "content": """<h2>1. Historical Branches</h2>
                <p>Following the Prophet's passing in 632 CE, the Muslim community developed two major historic branches—<b>Sunni</b> (emphasizing community consensus and four major legal schools) and <b>Shia</b> (emphasizing spiritual leadership through the Prophet's household, <em>Ahl al-Bayt</em>).</p>
                <h2>2. Sufism (Tasawwuf)</h2>
                <p>Sufism represents the interior, contemplative dimension of Islam—focusing on purification of the heart, remembrance of God (<em>dhikr</em>), poetry (Rumi, Hafiz, Ibn Arabi), and selfless service.</p>""",
                        },
                        {
                            "slug": "islam-in-west-africa-and-nigeria",
                            "title": "Islam in West Africa and Nigeria: Trade, Scholarship, and Coexistence",
                            "subtitle": "From Kanem-Bornu and Sokoto to modern Igbo-Muslim and interfaith relations",
                            "order": 3,
                            "sources": "Hiskett, M. (1984), The Development of Islam in West Africa; Clarke, P. B. (1982).",
                            "content": """<h2>1. Trans-Saharan Arrival and Scholarship</h2>
                <p>Islam entered the savanna regions of Kanem-Bornu and Hausaland between the 11th and 14th centuries via merchants and scholars, later flourishing in cities such as Kano, Katsina, and Zaria alongside the intellectual legacy of Timbuktu.</p>
                <h2>2. Southeastern Nigeria and Interfaith Ties</h2>
                <p>In Igboland, commercial migration, intermarriage, and urban trade networks established small, settled Muslim communities in cities like Enugu, Onitsha, Owerri, Aba, and Nsukka—fostering practical everyday coexistence alongside Christian and <em>Odinala</em> neighbors.</p>""",
                        },
                        {
                            "slug": "islamic-ethics-sharia-and-social-justice",
                            "title": "Islamic Ethics, Law (Fiqh), and Social Stewardship",
                            "subtitle": "Justice (Adl), mercy (Rahma), commercial integrity, and charitable endowments (Waqf)",
                            "order": 4,
                            "sources": "Kamali, M. H. (2008), Shari'ah Law: An Introduction.",
                            "content": """<h2>1. Higher Objectives of Law (Maqasid al-Shariah)</h2>
                <p>Classical Islamic jurisprudence frames ethical law around protecting five core values: <b>life</b>, <b>faith</b>, <b>intellect</b>, <b>family/lineage</b>, and <b>property</b>.</p>
                <h2>2. Commercial and Environmental Ethics</h2>
                <p>Islamic ethics forbids fraud, hoarding, and exploitative usury while encouraging transparent contracts, fair weights and measures, and stewardship of shared natural resources.</p>""",
                        },
                        {
                            "slug": "islam-christianity-and-odinala-comparative-notes",
                            "title": "Islam, Christianity, and Odinala: Comparative Ethical Horizons",
                            "subtitle": "Shared reverence for one Creator, lunar timekeeping, honesty, and hospitality",
                            "order": 5,
                            "sources": "Nkomigbo Comparative Religion Archive.",
                            "content": """<h2>1. Shared Foundations</h2>
                <p>Despite distinct scriptures and rituals, Islam, Christianity, and Igbo <em>Odinala</em> converge on key moral pillars: belief in a supreme Creator, accountability for one's actions, respect for elders, sacred hospitality, and truthfulness.</p>
                <h2>2. Lunar Calendar Parallels</h2>
                <p>Islam's strictly lunar <em>Hijri</em> calendar shares with the Amuzhi 13-<em>Ọnwa</em> calendar a deep attentiveness to visual moon phases as markers of communal prayer, fasting, and seasonal renewal.</p>""",
                        },
                    ],

                    "religion": [
                        {
                            "slug": "comparative-religion-framework-and-methodology",
                            "title": "Comparative Religion: Studying World Faiths With Fairness and Precision",
                            "subtitle": "Phenomenology, insider vs. outsider perspectives, and avoiding reductive labels",
                            "order": 1,
                            "sources": "Eliade, M. (1959), The Sacred and the Profane; Smart, N. (1996), Dimensions of the Sacred.",
                            "content": """<h2>1. Ninian Smart's Seven Dimensions</h2>
                <p>Comparative scholars analyze living religions across seven balanced dimensions rather than doctrine alone:</p>
                <ul>
                  <li><b>Doctrinal &amp; Philosophical:</b> Core teachings about ultimate reality.</li>
                  <li><b>Narrative &amp; Mythic:</b> Sacred stories, origins, and exemplars.</li>
                  <li><b>Ritual &amp; Practical:</b> Prayer, festivals, sacrifice, and initiation.</li>
                  <li><b>Experiential &amp; Mystical:</b> Inner awe, conversion, and contemplative insight.</li>
                  <li><b>Ethical &amp; Legal:</b> Moral norms governing justice, family, and nature.</li>
                  <li><b>Social &amp; Institutional:</b> Communities, priesthoods, and assemblies.</li>
                  <li><b>Material &amp; Artistic:</b> Architecture, music, scripts, and symbols.</li>
                </ul>""",
                        },
                        {
                            "slug": "abrahamic-dharmic-and-indigenous-worldviews",
                            "title": "Abrahamic, Dharmic, East Asian, and Indigenous Traditions",
                            "subtitle": "Comparing linear history, cyclical renewal, cosmic harmony, and ancestral balance",
                            "order": 2,
                            "sources": "Smith, H. (1991), The World's Religions; Mbiti, J. S. (1969).",
                            "content": """<h2>1. Abrahamic Traditions (Judaism, Christianity, Islam)</h2>
                <p>Centered on strict monotheism, prophetic revelation, sacred scripture, and moral responsibility within linear historical time.</p>
                <h2>2. Dharmic &amp; East Asian Traditions (Hinduism, Buddhism, Jainism, Sikhism, Daoism, Confucianism)</h2>
                <p>Emphasize cosmic order (<em>Dharma</em> / <em>Dao</em>), liberation from suffering, ethical discipline, and alignment between inner awareness and natural rhythm.</p>
                <h2>3. Indigenous Traditions (Including Igbo Odinala)</h2>
                <p>Rooted in ecological reciprocity, oral memory, sacred land (<em>Ala</em>), mediating spirits, and intergenerational accountability to ancestors.</p>""",
                        },
                        {
                            "slug": "sacred-texts-oral-traditions-and-hermeneutics",
                            "title": "Sacred Texts, Oral Canon, and the Art of Interpretation (Hermeneutics)",
                            "subtitle": "Reading literal, allegorical, moral, and mystical layers across world scriptures",
                            "order": 3,
                            "sources": "Armstrong, K. (2006), The Great Transformation.",
                            "content": """<h2>1. Written and Oral Canons</h2>
                <p>Whether preserved in manuscript (Torah, Bible, Qur'an, Vedas, Tripitaka, Dao De Jing) or in living oral poetry and proverbs (<em>Ọfọ</em> invocations, <em>Ifa/Afa</em> verses), sacred traditions rely on layered interpretation.</p>
                <h2>2. Four Classic Levels of Meaning</h2>
                <p>Comparative hermeneutics distinguishes <b>literal/historical</b> meaning, <b>moral/ethical</b> application, <b>symbolic/allegorical</b> resonance, and <b>contemplative/mystical</b> realization.</p>""",
                        },
                        {
                            "slug": "comparative-ethics-and-the-golden-rule",
                            "title": "Comparative Ethics: Reciprocity, Justice, and Ecological Stewardship",
                            "subtitle": "How diverse traditions converge on compassion, truth, and human dignity",
                            "order": 4,
                            "sources": "Küng, H. (1991), Global Responsibility.",
                            "content": """<h2>1. Universal Reciprocity</h2>
                <p>Across cultures—from Christian and Islamic ethics to Confucianism, Buddhism, and Igbo proverbs (<em>Egbe bere, ugo bere</em>: "Let the kite perch, let the eagle perch")—moral systems reject arbitrary harm and uphold mutual fairness.</p>
                <h2>2. Ecological Accountability</h2>
                <p>Traditional land ethics (<em>Nsọ Ala</em>), Islamic stewardship (<em>khalifa</em>), and Dharmic non-harm (<em>ahimsa</em>) remind modern societies that ethics extends to rivers, soil, animals, and future generations.</p>""",
                        },
                        {
                            "slug": "religious-literacy-pluralism-and-peacebuilding",
                            "title": "Religious Literacy, Pluralism, and Peacebuilding in Nigeria and Beyond",
                            "subtitle": "Moving beyond stereotyping toward informed, respectful coexistence",
                            "order": 5,
                            "sources": "Nkomigbo Comparative Religion Archive.",
                            "content": """<h2>1. Why Religious Literacy Matters</h2>
                <p>Conflict often grows from caricature rather than genuine disagreement. Accurate knowledge of neighboring faiths reduces prejudice and protects civic trust.</p>
                <h2>2. Open Inquiry</h2>
                <p>Nkomigbo treats <b>Christianity</b>, <b>Islam</b>, <b>Odinala</b>, <b>Belief Systems</b>, and <b>Esoterism</b> with equal scholarly respect—inviting readers to study primary concepts clearly and think independently.</p>""",
                        },
                    ],

    "esoterism": [
                    {
                        "slug": "afa-divination-and-sacred-binary-matrices",
                        "title": "Afa Divination: Sacred Binary Codes and Symbolic Interpretation",
                        "subtitle": "The 4-seed divining chain (Okwe Afa), 16 base combinations, and 256 diagnostic configurations",
                        "order": 1,
                        "sources": "Umeh, J. A. (1997), After God is Dibia: Igbo Cosmology, Divination &amp; Sacred Science in Nigeria.",
                        "content": """<h2>1. Mathematical Structure of Afa</h2>
            <p><em>Afa</em> is the classical Igbo divinatory science practiced by initiated <em>Dibia Afa</em>. Casting four half-shells of the <em>ukpa</em> or <em>ogbono</em> seed produces binary open/closed states—generating 16 primary configurations (<em>Isi Afa</em>) and 256 compound readings.</p>
            <h2>2. Diagnostic and Philosophical Role</h2>
            <p>Rather than superstition, <em>Afa</em> functions as a structured hermeneutic system linking personal decisions, ecological balance, ancestral obligations, and timing across the four-day Igbo week.</p>""",
                    },
                    {
                        "slug": "dibia-guilds-and-comparative-mystical-traditions",
                        "title": "Dibia Guilds (Afa, Ọgwụ, Aja) and Comparative Mystical Traditions",
                        "subtitle": "Priestly healers, herbal pharmacopoeia, and parallels with global contemplative traditions",
                        "order": 2,
                        "sources": "Arinze, F. A. (1970), Sacrifice in Ibo Religion; Umeh, J. A. (1999).",
                        "content": """<h2>1. Three Specializations of Dibia</h2>
            <ul>
              <li><b>Dibia Afa:</b> Seer and diviner who interprets symbolic codes and spiritual causality.</li>
              <li><b>Dibia Ọgwụ:</b> Master herbalist and physician versed in botanical pharmacology and psychosomatic healing.</li>
              <li><b>Dibia Aja:</b> Ritual specialist who restores cosmic harmony through prescribed offerings and purification.</li>
            </ul>""",
                    },
                    {
                        "slug": "igbo-numerology-and-sacred-geometry",
                        "title": "Sacred Numbers and Spatial Geometry in Igbo Cosmology",
                        "subtitle": "Meanings of 4 (Izu), 7 (Asaa), 8 (Asatọ), and concentric shrine architecture",
                        "order": 3,
                        "sources": "Onwuejeogwu, M. A. (1981); Umeh, J. A. (1997), After God is Dibia.",
                        "content": """<h2>1. Numerical Symbolism</h2>
            <p>Numbers in Igbo esoteric thought encode cosmic balance: <b>4</b> anchors the four market days and elements (<em>Eke, Orie, Afo, Nkwo</em>), <b>7</b> marks cycles of transition and completion, and <b>8</b> represents the double week (<em>Izu Abụọ</em>).</p>
            <h2>2. Concentric Ritual Space</h2>
            <p>From <em>Mbari</em> mud-sculpture houses to compound shrines, sacred geometry organizes inner sanctuaries in harmony with cardinal directions and ancestral altars.</p>""",
                    },
                    {
                        "slug": "hermeticism-rosicrucianism-and-golden-dawn",
                        "title": "Hermeticism, Rosicrucianism, and the Hermetic Order of the Golden Dawn",
                        "subtitle": "Classical Western esoteric lineages: correspondence, initiation, and symbolic synthesis",
                        "order": 4,
                        "sources": "Yates, F. A. (1964), Giordano Bruno and the Hermetic Tradition; Hanegraaff, W. J. (2012).",
                        "content": """<h2>1. Hermeticism</h2>
            <p>Rooted in the Greco-Egyptian <em>Corpus Hermeticum</em> and the <em>Emerald Tablet</em>, Hermeticism teaches the unity of mind and cosmos, the axiom <em>"as above, so below,"</em> and inner transformation through direct knowledge (<em>gnosis</em>)—echoing the Igbo balance between <em>Ala Mmụọ</em> and <em>Ụwa</em>.</p>
            <h2>2. Rosicrucianism</h2>
            <p>Emerging in early 17th-century European manifestos (<em>Fama Fraternitatis</em>, <em>Confessio Fraternitatis</em>) and later fraternal orders, Rosicrucianism uses the symbol of the rose and cross to represent spiritual refinement, philosophical study, philanthropy, and harmony between science and mysticism.</p>
            <h2>3. The Hermetic Order of the Golden Dawn</h2>
            <p>Founded in London in 1888, the Golden Dawn synthesized Kabbalah, astrology, tarot symbolism, alchemy, and ceremonial ritual into a structured graded curriculum of symbolic study and meditative visualization.</p>""",
                    },
                    {
                        "slug": "mental-science-new-thought-and-inner-discipline",
                        "title": "Mental Science, New Thought, and Mind-Power Traditions",
                        "subtitle": "Affirmative thought, attention, self-mastery, and parallels with Onye kwe, Chi ya ekwe",
                        "order": 5,
                        "sources": "Holmes, E. (1926), The Science of Mind; Troward, T. (1904), The Edinburgh Lectures on Mental Science.",
                        "content": """<h2>1. Core Principles of Mental Science</h2>
            <p>19th- and 20th-century Mental Science (associated with Phineas Quimby, Thomas Troward, and Ernest Holmes) explores the relationship between conscious belief, subconscious habit, emotional discipline, and practical life outcomes.</p>
            <h2>2. Dialogue With Igbo Philosophy</h2>
            <p>The emphasis on aligned intention and disciplined action resonates directly with the classic Igbo proverb <em>Onye kwe, Chi ya ekwe</em> ("When a person affirms with resolve, their personal <em>Chi</em> affirms alongside them").</p>""",
                    },
                    {
                    "slug": "esoterism-downloadable-study-scripts-and-resources",
                    "title": "Esoterism Study Scripts, Public-Domain Archives &amp; Downloadable Links",
                    "subtitle": "Free public-domain libraries for Hermeticism, Rosicrucianism, Golden Dawn, Mental Science, and sacred texts",
                    "order": 6,
                    "sources": "Global Grey Ebooks; Internet Sacred Text Archive; Project Gutenberg; Nkomigbo Open Reference Archive.",
                    "content": """<h2>1. Free Public-Domain Esoteric &amp; Sacred Text Archives</h2>
        <p>Readers researching Hermeticism, Rosicrucianism, the Golden Dawn, Mental Science, and comparative sacred literature can browse and download free public-domain texts directly from these established open archives:</p>
        <ul>
          <li><b>Global Grey Ebooks — Esoteric &amp; Occult Library:</b> Curated free PDF, EPUB, and Kindle downloads covering Hermeticism, Rosicrucianism, Mental Science (Troward, Holmes, Atkinson), Alchemy, and comparative symbolism. <a href="https://www.globalgreyebooks.com/esoteric-and-occult-ebooks.html" target="_blank" rel="noopener">Visit Global Grey Ebooks &rarr;</a></li>
          <li><b>Internet Sacred Text Archive:</b> One of the largest free repositories of world scriptures, Hermetic texts (<em>Corpus Hermeticum</em>, <em>Emerald Tablet</em>), Kabbalah, alchemy, mythology, and comparative mysticism. <a href="https://sacred-texts.com/" target="_blank" rel="noopener">Visit Sacred-Texts.com &rarr;</a></li>
          <li><b>Project Gutenberg — Philosophy &amp; Esoteric Classics:</b> Free plain-text, EPUB, and HTML editions of classical philosophy, New Thought, and historical religious texts. <a href="https://www.gutenberg.org/" target="_blank" rel="noopener">Visit Project Gutenberg &rarr;</a></li>
          <li><b>Internet Archive (Ancient &amp; Rare Books):</b> Digitized historical scans of early Rosicrucian manifestos, Golden Dawn reference works, and out-of-print African ethnographic texts. <a href="https://archive.org/details/texts" target="_blank" rel="noopener">Visit Internet Archive Texts &rarr;</a></li>
        </ul>
        <h2>2. Key Starting Texts by Lineage</h2>
        <ul>
          <li><b>Hermeticism:</b> <em>The Corpus Hermeticum</em>, <em>The Emerald Tablet</em>, and <em>The Kybalion</em> (Three Initiates).</li>
          <li><b>Rosicrucianism:</b> <em>Fama Fraternitatis</em> (1614) and <em>Confessio Fraternitatis</em> (1615).</li>
          <li><b>Mental Science / New Thought:</b> Thomas Troward's <em>The Edinburgh Lectures on Mental Science</em> (1904) and Ernest Holmes's <em>The Science of Mind</em> (1926).</li>
          <li><b>Igbo Cosmology &amp; Afa Cross-Reference:</b> Compare these global texts alongside Nkomigbo's own <em>Afa Divination</em>, <em>Dibia Guilds</em>, and <em>Odinala</em> chapters.</li>
        </ul>""",
                },
                ],
    "odinala": [
                {
                    "slug": "four-market-days-and-four-elements-of-nature",
                    "title": "Eke, Orie, Afo, Nkwo: The Four Market Days and Four Elements of Nature",
                    "subtitle": "Eke (Fire), Orie (Water), Afo (Earth), Nkwo (Air) — Spatial, temporal, and spiritual order",
                    "order": 1,
                    "sources": "Onwuejeogwu, M. A. (1981); Nkomigbo Amuzhi &amp; Odinala Primary Field Archive (Aba).",
                    "content": """<h2>1. Elemental Correspondence</h2>
        <p>The four-day Igbo week (<em>Izu</em>) anchors market commerce, ritual observances, naming, and ecological planning in four elemental forces:</p>
        <ul>
          <li><b>EKE — Fire (Ọkụ):</b> Light, initiation, creative spark, founding of enterprises and trade routes.</li>
          <li><b>ORIE — Water (Mmiri):</b> Flow, emotional clarity, cleansing, riverine commerce, and fishing tides.</li>
          <li><b>AFO — Earth (Ala):</b> Grounding, harvest, fertility, stability, and major agricultural markets.</li>
          <li><b>NKWO — Air (Ikuku):</b> Spirit, breath, reflection, ancestral communication, and transition.</li>
        </ul>
        <h2>2. Four Cardinal Directions</h2>
        <p>In classical Igbo spatial orientation, the four market spirits correspond to East (Eke), West (Orie), North (Afo), and South (Nkwo), unifying time and geography into a single living compass.</p>""",
                },
                {
                    "slug": "ala-earth-goddess-and-omenala-moral-law",
                    "title": "Ala (Ani) and Omenala: The Earth Goddess as Custodian of Moral Law",
                    "subtitle": "Why crimes against community and ecology are Nsọ Ala (abominations against the Earth)",
                    "order": 2,
                    "sources": "Isichei, E. (1976); Meek, C. K. (1937), Law and Authority in a Nigerian Tribe.",
                    "content": """<h2>1. Ala as Moral Arbiter</h2>
        <p><b>Ala</b> (or <em>Ani</em>) is the sacred Earth force—giver of food, resting place of ancestors, and supreme guardian of public morality. Laws rooted in this order are called <b>Omenala</b> ("that which obtains on the land").</p>
        <h2>2. Nsọ Ala and Ecological Ethics</h2>
        <p>Murder, theft of seed yams, poisoning streams, falsifying land boundaries, and abuse of vulnerable kin constitute <em>Nsọ Ala</em>—offenses requiring public confession, restitution, and ritual cleansing (<em>Ikpu Ala</em>) to restore community well-being.</p>""",
                },
                {
                    "slug": "ofo-na-ogu-symbol-of-truth-and-innocence",
                    "title": "Ọfọ na Ogu: The Sacred Staff of Justice, Truth, and Moral Innocence",
                    "subtitle": "Eji m ọfọ na ogu — Holding clean hands in family and civic leadership",
                    "order": 3,
                    "sources": "Ejizu, C. I. (1986), Ọfọ: Igbo Ritual Symbol.",
                    "content": """<h2>1. The Ọfọ Branch</h2>
        <p>Cut from the <em>Detarium senegalense</em> tree, the <b>Ọfọ</b> staff is consecrated to embody truth, ancestral authority, and impartial justice. Lineage heads (<em>Ọkpara</em>) and <em>Ọzọ</em> titleholders strike the <em>Ọfọ</em> on the ground to seal prayers and judicial verdicts.</p>
        <h2>2. Ogu (Moral Innocence)</h2>
        <p>While <em>Ọfọ</em> represents righteous authority, <em>Ogu</em> represents clean hands and innocence before conflict. An Igbo elder invokes <em>Ọfọ na Ogu</em> to affirm that they have neither provoked injustice nor harmed an innocent neighbor.</p>""",
                },
            ],
    "pogrom": [
                {
                    "slug": "1966-pogroms-chronology-and-mass-displacement",
                    "title": "The 1966 Anti-Igbo Pogroms: Chronology, Scale, and Forced Exodus",
                    "subtitle": "May, July, and September–October 1966 massacres and the return of over 1.5 million refugees",
                    "order": 1,
                    "sources": "Achebe, C. (2012), There Was a Country; Forsyth, F. (1969), The Biafra Story; Eastern Region Ministry of Information Reports (1966).",
                    "content": """<h2>1. Waves of Violence (May–October 1966)</h2>
        <p>Following the political upheavals of January and July 1966, coordinated attacks targeted Eastern Nigerians—predominantly Ndị Igbo—living across Northern Nigerian cities including Kano, Kaduna, Zaria, Jos, Sokoto, and Maiduguri in May, late July, and late September–October 1966.</p>
        <h2>2. Humanitarian Exodus</h2>
        <p>Tens of thousands were killed and over 1.5 million survivors fled back to the Eastern Region via crowded trains, lorries, and airlifts. Absorbing and rehabilitating this displaced population became the immediate humanitarian crisis preceding the 1967 constitutional breakdown.</p>""",
                },
                {
                    "slug": "aburi-accord-january-1967-constitutional-record",
                    "title": "The Aburi Accord (January 4–5, 1967): The Last Peaceful Confederation Proposal",
                    "subtitle": "Verbatim agreements in Aburi, Ghana, and the breakdown of implementation",
                    "order": 2,
                    "sources": "Verbatim Report of the Meeting of the Nigerian Military Leaders Held at Peduase Lodge, Aburi, Ghana (4–5 January 1967).",
                    "content": """<h2>1. Core Agreements at Aburi</h2>
        <p>Hosted by Ghana's Lt.-Gen. Joseph Ankrah, Nigerian federal and regional leaders agreed to renounce the use of force, reorganize the military under regional area commands, and require unanimous Supreme Military Council concurrence on major national decisions.</p>
        <h2>2. Divergence and Aftermath</h2>
        <p>Subsequent federal decrees altered the agreed confederate framework, deepening the constitutional impasse that led to the Eastern Region Consultative Assembly mandate of May 1967.</p>""",
                },
            ],
    "resistance": [
                {
                    "slug": "traditions-of-igbo-civic-and-self-determination-advocacy",
                    "title": "Traditions of Igbo Civic Resistance and Self-Determination Advocacy",
                    "subtitle": "From anti-colonial tax protests and constitutional federalism to modern human-rights movements",
                    "order": 1,
                    "sources": "Sklar, R. L. (1963), Nigerian Political Parties; Nnoli, O. (1978), Ethnic Politics in Nigeria.",
                    "content": """<h2>1. Intellectual and Constitutional Advocacy</h2>
        <p>Across the twentieth and twenty-first centuries, Igbo thinkers, jurists, labor leaders, and student unions consistently championed fiscal federalism, minority rights protection, and democratic accountability.</p>
        <h2>2. Diaspora and Global Human-Rights Documentation</h2>
        <p>Civil society organizations and diaspora scholars continue to document historical memory, advocate for constitutional restructuring, and preserve cultural self-awareness through open educational platforms like Nkomigbo.</p>""",
                },
                {
                    "slug": "nonviolent-civil-disobedience-and-market-boycotts",
                    "title": "Nonviolent Civil Disobedience, Sit-Ins, and Market Boycotts",
                    "subtitle": "Traditional collective sanctions adapted into modern civic protest across Igboland",
                    "order": 2,
                    "sources": "Van Allen, J. (1972), 'Sitting on a Man'; Afigbo, A. E. (1972), The Warrant Chiefs.",
                    "content": """<h2>1. Moral Withdrawal of Consent</h2>
        <p>Pre-colonial Igbo governance relied on consensus rather than standing armies. When an elder or leader violated <em>Omenala</em>, communities withdrew cooperation through market closures, public song-satire, and collective sit-ins (<em>ịwụ</em>).</p>
        <h2>2. Continuity in Modern Advocacy</h2>
        <p>During the 20th century, trade unions, market women's associations, and professional guilds adapted these same nonviolent tools to contest arbitrary taxation, colonial decrees, and economic marginalization.</p>""",
                },
                {
                    "slug": "igbo-legal-thought-and-constitutional-federalism",
                    "title": "Igbo Legal Thought, Human Rights, and Constitutional Federalism",
                    "subtitle": "Jurists, public intellectuals, and the defense of regional autonomy in Nigeria",
                    "order": 3,
                    "sources": "Nwabueze, B. (1982), A Constitutional History of Nigeria; Sklar, R. L. (1963).",
                    "content": """<h2>1. Rule of Law and Separation of Powers</h2>
        <p>Igbo legal scholars have consistently argued that durable multi-ethnic federations require decentralized authority, enforceable bill-of-rights protections, and local control over economic development.</p>
        <h2>2. Fiscal Federalism Debates</h2>
        <p>From First Republic constitutional conferences to contemporary national dialogues, fiscal federalism remains a central pillar of civic advocacy for equitable infrastructure and self-reliance.</p>""",
                },
                {
                    "slug": "diaspora-advocacy-and-global-memory-networks",
                    "title": "Diaspora Advocacy, Archival Preservation, and Global Memory",
                    "subtitle": "How overseas Igbo organizations sustain human-rights awareness and historical truth",
                    "order": 4,
                    "sources": "Nkomigbo Community Archive; Contemporary Diaspora Civic Reports.",
                    "content": """<h2>1. Documentation as Resistance</h2>
        <p>Preserving primary sources, oral testimonies, and endangered orthography ensures that historical narratives cannot be erased or distorted across generations.</p>
        <h2>2. Transnational Solidarity</h2>
        <p>Cultural unions, legal defense funds, and academic networks across Africa, Europe, and the Americas coordinate humanitarian relief, scholarship endowments, and public education initiatives.</p>""",
                },
                {
                    "slug": "youth-digital-media-and-cultural-revival",
                    "title": "Youth Movements, Digital Media, and Linguistic Self-Determination",
                    "subtitle": "Reclaiming Igbo language, scripts, and heritage in the 21st-century public square",
                    "order": 5,
                    "sources": "Nkomigbo Primary Research Archive (Aba, Abia State).",
                    "content": """<h2>1. Digital Archives and Open Knowledge</h2>
        <p>A new generation of writers, engineers, and educators is using open web platforms, podcasts, and mobile keyboards to reverse language shift and publish accurate Igbo scholarship globally.</p>
        <h2>2. Cultural Confidence</h2>
        <p>True self-determination begins with clear thought in one's own mother tongue—connecting historical resilience directly to linguistic renewal and community enterprise.</p>""",
                },
            ],
    "biafra": [
                {
                    "slug": "republic-of-biafra-1967-1970-history-and-humanitarian-crisis",
                    "title": "The Republic of Biafra (1967–1970): Sovereignty, Blockade, and Survival",
                    "subtitle": "From the May 30, 1967 declaration to the Uli airlift and January 1970 ceasefire",
                    "order": 1,
                    "sources": "Madiebo, A. A. (1980), The Nigerian Revolution and the Biafran War; Stremlau, J. J. (1977), The International Politics of the Nigerian Civil War.",
                    "content": """<h2>1. Declaration and Conflict (1967–1970)</h2>
        <p>On May 30, 1967, following the mandate of the Eastern Region Consultative Assembly, Lt.-Col. Chukwuemeka Odumegwu Ojukwu proclaimed the independent Republic of Biafra. War broke out on July 6, 1967, lasting thirty months until January 15, 1970.</p>
        <h2>2. Blockade and International Relief</h2>
        <p>A comprehensive land, sea, and air blockade severed food and medical imports, resulting in severe famine and between one and three million civilian deaths. International churches and humanitarian agencies mounted the historic night-time relief airlift into Uli airstrip.</p>""",
                },
                {
                    "slug": "rapra-biafran-scientific-and-engineering-ingenuity",
                    "title": "RAPRA and Wartime Technological Self-Reliance (1967–1970)",
                    "subtitle": "Indigenous fuel refining, telecommunications, and engineering under total blockade",
                    "order": 2,
                    "sources": "Oragwu, F. N. C. (1989), Scientific and Technological Aspects of the War.",
                    "content": """<h2>1. Research and Production (RAPRA)</h2>
        <p>Cut off from global supply chains, scientists, engineers, and technicians from the University of Nigeria, Nsukka, organized the Research and Production (RAPRA) directorate—designing modular petroleum refineries, telecommunications transmitters, agricultural processing units, and defensive hardware from local materials.</p>""",
                },
                {
                    "slug": "post-war-reconstruction-and-economic-recovery",
                    "title": "Post-War Reconstruction, Resilience, and the Twenty-Pound Policy (1970–1980)",
                    "subtitle": "How communities rebuilt schools, markets, and industry from scratch after January 1970",
                    "order": 4,
                    "sources": "Achebe, C. (2012), There Was a Country; Forrest, T. (1994), The Advance of African Capital.",
                    "content": """<h2>1. Immediate Economic Challenges</h2>
        <p>Following the January 1970 ceasefire, the federal banking policy exchanged Biafran currency balances for a flat £20 sterling regardless of prior savings, wiping out liquid capital across the former Eastern Region.</p>
        <h2>2. Grassroots Rebuilding</h2>
        <p>Through town unions, self-help levies, and the <em>Igba Boi</em> apprenticeship system, communities rebuilt schools, roads, and commercial corridors in Aba, Onitsha, and Nnewi within a single decade.</p>""",
                },
            ],
    "nigeria": [
                {
                    "slug": "amalgamation-federalism-and-the-national-question",
                    "title": "1914 Amalgamation, Regional Federalism, and Nigeria's Structural Question",
                    "subtitle": "From the 1954–1963 First Republic regions to unitary centralization and fiscal debates",
                    "order": 1,
                    "sources": "Awolowo, O. (1947); Azikiwe, N. (1943); Elaigwu, J. I. (2005), The Politics of Federalism in Nigeria.",
                    "content": """<h2>1. Constitutional Evolution</h2>
        <p>Lord Lugard's 1914 amalgamation joined the Northern and Southern Protectorates into a single colonial administration while preserving distinct legal and educational systems. At independence in 1960 and republican status in 1963, Nigeria operated a competitive three-region (later four-region) federation with substantial regional fiscal autonomy.</p>
        <h2>2. Centralization and Contemporary Debate</h2>
        <p>Successive military decrees between 1966 and 1999 concentrated revenue allocation, policing, railways, and mineral rights in the federal center—fueling ongoing national debates over restructuring, state policing, and regional economic autonomy.</p>""",
                },
                {
                    "slug": "aba-onitsha-nnewi-igbo-industrial-and-commercial-corridor",
                    "title": "Aba, Onitsha, and Nnewi: Indigenous Enterprise and Apprenticeship (Igba Boi)",
                    "subtitle": "How Igbo commercial hubs drive West African manufacturing and trade",
                    "order": 2,
                    "sources": "Forrest, T. (1994), The Advance of African Capital; Harvard Business Review case studies on Igba Boi.",
                    "content": """<h2>1. The Southeast Enterprise Triangle</h2>
        <p>Aba (leatherworks, garments, fabrication), Onitsha (West Africa's largest open-air distribution market), and Nnewi (automotive parts and industrial manufacturing) form a resilient, self-financed industrial corridor.</p>
        <h2>2. Igba Boi (Traditional Business Apprenticeship)</h2>
        <p>Under <em>Igba Boi</em>, established entrepreneurs mentor young apprentices for 5–7 years before providing seed capital (<em>ịdụ odibo</em>) to launch independent ventures—creating one of the world's most effective grassroots venture-capital ecosystems.</p>""",
                },
            ],
    "africa": [
                {
                    "slug": "igbo-ukwu-nok-and-pre-colonial-african-metallurgy",
                    "title": "Igbo-Ukwu, Nok, and Ancient West African Metallurgy",
                    "subtitle": "9th-century lost-wax bronze casting and trans-regional African trade networks",
                    "order": 1,
                    "sources": "Shaw, T. (1970), Igbo-Ukwu: An Account of Archaeological Discoveries in Eastern Nigeria.",
                    "content": """<h2>1. Archaeological Breakthrough at Igbo-Ukwu</h2>
        <p>Excavations led by Thurstan Shaw at Igbo-Ukwu (Anambra) uncovered 9th-century CE leaded-bronze vessels, roped pots, ceremonial staff heads, and over 165,000 glass and carnelian beads—demonstrating an indigenous West African bronze-casting tradition centuries before European coastal contact.</p>
        <h2>2. Continental Trade Connectivity</h2>
        <p>Isotopic and material analyses show copper from local Nigerian mines alongside beads linked to Saharan and Indian Ocean trade routes, situating early Igbo civilization within a vibrant pan-African exchange network.</p>""",
                },
                {
                    "slug": "nile-valley-kush-and-classical-african-civilizations",
                    "title": "Nile Valley, Kush, and Classical African Civilizations",
                    "subtitle": "Kemet, Meroë, Aksum, and continental traditions of astronomy, writing, and statecraft",
                    "order": 2,
                    "sources": "Diop, C. A. (1974), The African Origin of Civilization; Ehret, C. (2002).",
                    "content": """<h2>1. Early Urban and Scientific Centers</h2>
        <p>Across the Nile Valley and Horn of Africa, Kemet, Kerma, Kush (Meroë), and Aksum pioneered monumental stone architecture, iron smelting, indigenous writing systems (hieroglyphics, Meroitic, Ge'ez), and solar-lunar calendar science.</p>
        <h2>2. Continental Parallels</h2>
        <p>Comparative scholarship highlights shared African themes across millennia: sacred kingship tied to ecological balance, lunar-agricultural calendars, and matrilineal or dual-gendered civic institutions.</p>""",
                },
                {
                    "slug": "sahelian-empires-ghana-mali-and-songhai",
                    "title": "Great Sahelian Empires: Ghana, Mali, Songhai, and Timbuktu Scholarship",
                    "subtitle": "Gold-salt commerce, university networks, and West African intellectual heritage",
                    "order": 3,
                    "sources": "Levtzion, N. (1973), Ancient Ghana and Mali; Hunwick, J. (1999), Timbuktu and the Songhay Empire.",
                    "content": """<h2>1. Commercial and Civic Architecture</h2>
        <p>Between the 8th and 16th centuries, Wagadu (Ghana), Mali, and Songhai governed vast trade corridors linking West African goldfields to the Mediterranean, maintaining provincial administration, coinage, and diplomatic embassies.</p>
        <h2>2. Centers of Written Knowledge</h2>
        <p>Libraries in Timbuktu, Djenné, and Gao preserved hundreds of thousands of manuscripts covering law, astronomy, medicine, mathematics, and history—challenging the myth of a pre-colonial continent without scholarship.</p>""",
                },
                {
                    "slug": "great-zimbabwe-benin-and-southern-central-kingdoms",
                    "title": "Great Zimbabwe, Benin, Kongo, and Pan-African Urban Traditions",
                    "subtitle": "Dry-stone architecture, royal guilds, and indigenous African engineering",
                    "order": 4,
                    "sources": "Pikirayi, I. (2001), The Zimbabwe Culture; Thornton, J. (1998).",
                    "content": """<h2>1. Architectural and Guild Mastery</h2>
        <p>From the mortarless granite enclosures of Great Zimbabwe to the planned earthen ramparts (<em>Iya</em>) of Benin and the woven raffia economies of Kongo, pre-colonial Africa developed diverse urban forms adapted to local ecology.</p>
        <h2>2. Shared Heritage of Self-Reliance</h2>
        <p>Placing Igbo history within this wider continental mosaic reinforces how African civilizations independently innovated metallurgy, governance, commerce, and art long before modern borders.</p>""",
                },
            ],
    "uk": [
                {
                    "slug": "igbo-presence-and-scholarship-in-britain",
                    "title": "Ndị Igbo in the United Kingdom: From 18th-Century Abolitionists to Modern Diaspora",
                    "subtitle": "Equiano, the West African Students' Union (WASU), and contemporary British-Igbo institutions",
                    "order": 1,
                    "sources": "Adi, H. (1998), West Africans in Britain 1900–1960; Fryer, P. (1984), Staying Power.",
                    "content": """<h2>1. Historical Foundations (1780s–1960)</h2>
        <p>From Olaudah Equiano's 1789 <em>Interesting Narrative</em> in London to 20th-century Igbo students, jurists, and physicians active in the West African Students' Union (WASU), Britain served as a key site of anti-colonial scholarship and cultural organization.</p>
        <h2>2. Contemporary UK Diaspora</h2>
        <p>Today, vibrant Igbo cultural unions, language schools, New Yam festivals, and professionals across London, Manchester, Birmingham, and Glasgow sustain living ties with communities across southeastern Nigeria.</p>""",
                },
                {
                    "slug": "wasu-and-anti-colonial-igbo-students-in-london",
                    "title": "Igbo Students, WASU, and Anti-Colonial Intellectual Life in Britain (1925–1960)",
                    "subtitle": "Legal inns, medical schools, and constitutional debates in interwar and post-war London",
                    "order": 2,
                    "sources": "Adi, H. (1998), West Africans in Britain 1900–1960.",
                    "content": """<h2>1. Intellectual Networks in London</h2>
        <p>During the 1930s–1950s, Igbo scholars studying law, medicine, and engineering in London, Oxford, Cambridge, and Edinburgh used the West African Students' Union (WASU) to debate self-government, federalism, and African cultural dignity.</p>
        <h2>2. Return and Institution Building</h2>
        <p>Many returned home to establish newspapers, secondary schools, universities, and civic associations that shaped mid-century West Africa.</p>""",
                },
                {
                    "slug": "british-igbo-cultural-unions-and-language-schools",
                    "title": "British-Igbo Cultural Unions, Town Associations, and Language Schools",
                    "subtitle": "Passing down Igbo speech, proverbs, and Iri Ji Ọhụrụ to new generations in the UK",
                    "order": 3,
                    "sources": "UK Igbo Community Archive &amp; Town Union Records.",
                    "content": """<h2>1. Community Support Structures</h2>
        <p>Regional town unions across London, Manchester, Birmingham, Leeds, and Glasgow function as mutual-aid networks—supporting new arrivals, funding hometown boreholes and clinics, and hosting annual cultural assemblies.</p>
        <h2>2. Intergenerational Transmission</h2>
        <p>Weekend Igbo language schools and youth cultural troupes ensure British-born children remain fluent in Igbo greetings, naming traditions, and moral values (<em>Omenala</em>).</p>""",
                },
                {
                    "slug": "british-archives-igbo-manuscripts-and-research",
                    "title": "UK Archives, Museums, and Igbo Historical Manuscripts",
                    "subtitle": "Navigating the British Library, National Archives (Kew), and university ethnographic collections",
                    "order": 4,
                    "sources": "The National Archives (UK), Colonial Office Records; Pitt Rivers Museum, Oxford.",
                    "content": """<h2>1. Primary-Source Repositories</h2>
        <p>Major British institutions hold early Igbo wordlists, missionary correspondence, colonial administrative reports, and photographic records covering 19th- and 20th-century southeastern Nigeria.</p>
        <h2>2. Critical Reading and Open Access</h2>
        <p>Researchers reading colonial-era archives benefit from cross-checking official dispatches against Igbo oral histories and indigenous scholarship published on platforms like Nkomigbo.</p>""",
                },
                {
                    "slug": "contemporary-igbo-professionals-and-civic-life-in-uk",
                    "title": "Contemporary Igbo Professionals, Enterprise, and Civic Life in Britain",
                    "subtitle": "Contributions across healthcare, law, academia, engineering, and creative industries",
                    "order": 5,
                    "sources": "ONS UK Census &amp; Contemporary Diaspora Profiles.",
                    "content": """<h2>1. Professional Excellence</h2>
        <p>British-Igbo physicians, nurses, barristers, academics, fintech engineers, and entrepreneurs play prominent roles across the NHS, UK universities, Parliament, and the City of London.</p>
        <h2>2. Homeland-Diaspora Bridge</h2>
        <p>Through remittances, tech mentorship, and educational partnerships, the UK diaspora remains a vital engine of investment and knowledge exchange with Igboland.</p>""",
                },
        ],
    "europe": [
                {
                    "slug": "igbo-diaspora-and-archival-collections-in-europe",
                    "title": "Continental Europe: Igbo Diaspora Communities and Archival Collections",
                    "subtitle": "Cultural associations across Germany, Ireland, France, Italy, and the Netherlands",
                    "order": 1,
                    "sources": "European Igbo Community Council Archives; Pitt Rivers &amp; Weltmuseum Ethnographic Catalogues.",
                    "content": """<h2>1. Growing Continental Communities</h2>
        <p>Over the past four decades, Igbo professionals, students, and entrepreneurs have established active town unions, cultural festivals, and Igbo language weekend schools across Dublin, Berlin, Frankfurt, Paris, Amsterdam, and Rome.</p>
        <h2>2. Museum Archives and Restitution Dialogue</h2>
        <p>European ethnographic museums hold significant historical photographs, <em>Uli</em> documentation, and ritual carvings collected during the colonial era—making digital open-access documentation vital for researchers worldwide.</p>""",
                },
                {
                    "slug": "early-european-travellers-and-coastal-accounts",
                    "title": "Early European Travellers and Coastal Accounts of the Bight of Biafra",
                    "subtitle": "Reading Portuguese, Dutch, and British maritime records critically (1500–1900)",
                    "order": 2,
                    "sources": "Dike, K. O. (1956); Isichei, E. (1976), A History of the Igbo People.",
                    "content": """<h2>1. Maritime Contact</h2>
        <p>Portuguese navigators reached the Bight of Biafra in the late 15th century, followed by Dutch, French, and British merchants trading primarily at coastal river ports.</p>
        <h2>2. Methodological Caution</h2>
        <p>Because European observers rarely entered the Igbo hinterland prior to the late 19th century, their accounts must be cross-checked with Igbo oral history and archaeological evidence such as Igbo-Ukwu.</p>""",
                },
                {
                    "slug": "igbo-studies-in-german-french-and-nordic-universities",
                    "title": "Igbo Studies and African Linguistics in European Universities",
                    "subtitle": "Academic research centers, orthography debates, and digital preservation",
                    "order": 3,
                    "sources": "SOAS, Leiden, Bayreuth, and Vienna African Studies Bibliographies.",
                    "content": """<h2>1. Linguistic Documentation</h2>
        <p>European Africanist departments in Germany, France, the Netherlands, and Austria have compiled dictionaries, tonal grammars, and comparative Bantu/Niger-Congo datasets that intersect directly with Igbo phonemic research.</p>
        <h2>2. Collaborative Scholarship</h2>
        <p>Open-access platforms like Nkomigbo bridge university repositories with living native speakers in Aba, Enugu, Awka, Owerri, and the diaspora.</p>""",
                },
                {
                    "slug": "restitution-of-igbo-art-and-cultural-heritage",
                    "title": "Cultural Restitution, Provenance Research, and Digital Repatriation",
                    "subtitle": "Returning physical artifacts and sharing high-resolution archives with homeland communities",
                    "order": 4,
                    "sources": "ICOM Ethical Guidelines; Nkomigbo Heritage Archive.",
                    "content": """<h2>1. Provenance Transparency</h2>
        <p>Contemporary European museum ethics increasingly emphasize transparent provenance research for bronzes, masks, textiles, and ritual staffs acquired during colonial expeditions.</p>
        <h2>2. Digital Repatriation</h2>
        <p>While formal restitution negotiations continue, open-access digital archives allow Igbo students and scholars to study their ancestral art freely.</p>""",
                },
            ],
    "arabs": [
                {
                    "slug": "trans-saharan-trade-and-arab-african-historical-encounters",
                    "title": "Trans-Saharan Trade and Historical Arab-African Encounters",
                    "subtitle": "Medieval Arabic geographers, Saharan caravan routes, and the Niger-Benue frontier",
                    "order": 1,
                    "sources": "Levtzion, N. &amp; Hopkins, J. F. P. (1981), Corpus of Early Arabic Sources for West African History.",
                    "content": """<h2>1. Medieval Geographers and Sudani Kingdoms</h2>
        <p>Between the 9th and 15th centuries, Arabic scholars such as Al-Bakri, Al-Idrisi, Ibn Battuta, and Ibn Khaldun documented the trans-Saharan gold, salt, copper, and book trade linking North Africa with Ghana, Mali, Songhai, and Kanem-Bornu.</p>
        <h2>2. Indirect Links to the Lower Niger Forest Zone</h2>
        <p>While dense tropical forest and tsetse ecology limited direct cavalry penetration into the Igbo heartland, northern trade goods—including horses (<em>ịnyịnya</em>), copper ingots, and beads—reached Nsukka and Nri markets through Niger-Benue middlemen.</p>""",
                },
                {
                    "slug": "arabic-manuscripts-and-west-african-historiography",
                    "title": "Medieval Arabic Manuscripts as Sources for West African History",
                    "subtitle": "What early travelogues reveal about commerce, diplomacy, and geography",
                    "order": 2,
                    "sources": "Levtzion, N. &amp; Hopkins, J. F. P. (1981).",
                    "content": """<h2>1. Trade and Diplomacy</h2>
        <p>Arabic-language chronicles provide rare dated records of West African royal courts, tax systems, caravan routes, and diplomatic exchanges across the Sahara between the 9th and 16th centuries.</p>
        <h2>2. Limits in Forest-Zone Coverage</h2>
        <p>Because authors rarely traveled south of the savanna belt, descriptions of forest-zone societies were often secondhand—requiring careful triangulation with archaeology and oral traditions.</p>""",
                },
                {
                    "slug": "ajami-script-and-comparative-indigenous-writing",
                    "title": "Ajami Adaptation Versus Indigenous Scripts (Nsibidi and Ndebe)",
                    "subtitle": "Comparing script adoption pathways across West African languages",
                    "order": 3,
                    "sources": "Zaslavsky, C. (1973); Nkomigbo Comparative Script Archive.",
                    "content": """<h2>1. Script Adaptation in West Africa</h2>
        <p>In savanna trade centers, local languages adapted Arabic script (<em>Ajami</em>) for poetry, correspondence, and legal records.</p>
        <h2>2. The Southeastern Contrast</h2>
        <p>In the Cross River and Igbo regions, indigenous graphic traditions like <em>Nsibidi</em> and modern phonemic innovations like <em>Ndebe</em> evolved independently to fit local phonology and symbolic culture.</p>""",
                },
                {
                    "slug": "modern-igbo-commerce-and-middle-east-trade-corridors",
                    "title": "Contemporary Igbo Commerce and Afro-Arab Trade Links",
                    "subtitle": "Dubai, Cairo, and modern manufacturing supply chains connecting Aba and Onitsha",
                    "order": 4,
                    "sources": "Contemporary West African Trade Reports.",
                    "content": """<h2>1. Modern Commercial Hubs</h2>
        <p>Over the past three decades, entrepreneurs from Aba, Onitsha, and Nnewi have built active import-export networks linking southeastern Nigeria with trade hubs across the Gulf and North Africa.</p>
        <h2>2. Cultural Exchange</h2>
        <p>Growing diaspora communities in cities like Dubai and Cairo contribute to professional exchange in engineering, logistics, and education.</p>""",
                },
            ],
    "about": [
                {
                    "slug": "what-is-nkomigbo-living-thesis-and-methodology",
                    "title": "What Is Nkomigbo? Mission, Methodology, and the 43-Letter Proof",
                    "subtitle": "Nko mi Igbo (Meditation on Igbo) — Built in Aba as an open, verifiable cultural archive",
                    "order": 1,
                    "sources": "Nkomigbo Primary Research Archive (Aba, Abia State).",
                    "content": """<h2>1. Meaning of Nkomigbo</h2>
        <p><b>Nkomigbo</b> (<em>Nko mi Igbo</em> — "Meditation on Igbo") is an open scholarly and cultural platform dedicated to restoring phonemic accuracy in written Igbo, preserving <em>Odinala</em> and <em>Amuzhi</em> lunar timekeeping, and documenting Igbo history without paywalls.</p>
        <h2>2. Core Methodological Principles</h2>
        <ul>
          <li><b>Phonemic Fidelity (43 Letters):</b> Distinguishing aspiration (<em>H</em>), nasalization (<em>~</em>), labialization, and true affricates (<em>zh, gh, ts</em>) through validated minimal pairs.</li>
          <li><b>Empirical Lunar-Ecological Time:</b> Grounding the 13-Ọnwa Amuzhi calendar and four-day market cycle (<em>Eke, Orie, Afo, Nkwo</em>) in observable lunar phases and regional ecology.</li>
          <li><b>Open Verification:</b> Every page invites community observations, dialectal comparisons, and primary-source citations.</li>
        </ul>""",
                },
                {
                    "slug": "how-to-contribute-and-cite-nkomigbo",
                    "title": "How to Contribute, Submit Field Observations, and Cite Nkomigbo",
                    "subtitle": "Guidelines for scholars, elders, students, and diaspora contributors",
                    "order": 2,
                    "sources": "Nkomigbo Editorial Standards.",
                    "content": """<h2>1. Submitting Observations</h2>
        <p>Visitors can submit linguistic examples, regional dialect variations, oral history notes, or factual corrections directly through the Community &amp; Observation portal.</p>
        <h2>2. Open Access Policy</h2>
        <p>All 22 core reference subjects remain freely readable for students, educators, and researchers worldwide.</p>""",
                },
                {
                    "slug": "amuzhi-calendar-and-awag-methodology",
                    "title": "Amuzhi Calendar &amp; AWAG: Lunar-Ecological Timekeeping Methodology",
                    "subtitle": "How 13 Ọnwa, 4 market days, and 58 African regions are synchronized",
                    "order": 3,
                    "sources": "Nkomigbo Amuzhi &amp; AWAG Technical Documentation.",
                    "content": """<h2>1. 13-Ọnwa Lunar Structure</h2>
        <p>Amuzhi tracks authentic visual lunar cycles—anchored by the 3-day Full Moon window, Pitch Dark Night (<em>Oji Ogbi</em>), and the repeating 4-day Igbo week (<em>Eke, Orie, Afo, Nkwo</em>).</p>
        <h2>2. Continental Scope (AWAG)</h2>
        <p><em>Amuzhi Weekly &amp; Global</em> extends the same lunar-phase planner across 58 African coastal and inland zones, aligning market rhythms with local tides, winds, and agricultural seasons.</p>""",
                },
                {
                    "slug": "monograph-editions-and-offline-archiving",
                    "title": "Print-Ready Monograph Editions and Offline Archiving",
                    "subtitle": "Supporting open scholarship through formatted PDF compendiums",
                    "order": 4,
                    "sources": "Nkomigbo Publishing Guide.",
                    "content": """<h2>1. Free Online, Formatted Offline</h2>
        <p>Every chapter on Nkomigbo stays free to read in the browser. For researchers, teachers, and libraries who prefer print-ready editions, formatted single-subject monographs and the complete 22-subject compendium PDF are available through the Monograph Store.</p>""",
                },
                {
                    "slug": "roadmap-and-open-research-agenda",
                    "title": "Research Roadmap: Expanding Oral Archives, Audio, and Dialects",
                    "subtitle": "Long-term milestones for the Nkomigbo living thesis",
                    "order": 5,
                    "sources": "Nkomigbo Editorial Roadmap.",
                    "content": """<h2>1. Upcoming Priorities</h2>
        <ul>
          <li><b>Voice &amp; Minimal-Pair Audio:</b> Native-speaker recordings across Igbo dialects demonstrating the 43-letter phonemic distinctions.</li>
          <li><b>Expanded Primary Sources:</b> Digitized bibliographies, maps, and oral history interviews.</li>
          <li><b>Community Peer Review:</b> Structured scholarly observations attached directly to reference chapters.</li>
        </ul>""",
                },
            ],
    "lang2": [
                {
                    "slug": "igbo-vowel-harmony-nkwekọrịta-ụdaume",
                    "title": "Nkwekọrịta Ụdaume: The Eight-Vowel Harmony System in Living Speech",
                    "subtitle": "Light (ATR-) vs. Heavy (ATR+) vowel sets governing affixes and verb conjugation",
                    "order": 1,
                    "sources": "Emenanjo, E. N. (1978), Elements of Modern Igbo Grammar; Williamson, K. (1972).",
                    "content": """<h2>1. The Two Symmetrical Vowel Sets</h2>
        <p>Modern Igbo divides its eight vowels into two harmony groups based on tongue-root advancement (+ATR vs. -ATR):</p>
        <ul>
          <li><b>Heavy Set (+ATR):</b> <b>e, i, o, u</b></li>
          <li><b>Light Set (-ATR):</b> <b>a, ị, ọ, ụ</b></li>
        </ul>
        <h2>2. How Harmony Shapes Everyday Grammar</h2>
        <p>Prefixes and suffixes automatically harmonize with the verb root. For example, the infinitive prefix <em>i-/ị-</em> yields <b>i-ri</b> ("to eat") with heavy <em>i</em>, but <b>ị-za</b> ("to sweep") with light <em>a</em>. Preserving sub-dots (<em>ị, ọ, ụ</em>) is essential for accurate reading and pronunciation.</p>""",
                },
                {
                    "slug": "tonal-grammar-and-semantic-precision",
                    "title": "Ụdaolu: Tonal Grammar and Meaning Distinction in Contemporary Igbo",
                    "subtitle": "High (´), Low (`), and Downstep (ˉ) tones across nouns, verbs, and associative constructions",
                    "order": 2,
                    "sources": "Green, M. M. &amp; Igwe, G. E. (1963), A Descriptive Grammar of Igbo.",
                    "content": """<h2>1. Tone as a Core Lexical Feature</h2>
        <p>Igbo is a register-tone language where pitch pattern distinguishes otherwise identical consonant-vowel sequences:</p>
        <ul>
          <li><b>ákwá</b> (High-High) = Cry / weeping</li>
          <li><b>àkwà</b> (Low-Low) = Bed / bridge</li>
          <li><b>àkwá</b> (Low-High) = Egg</li>
          <li><b>ákwà</b> (High-Low) = Cloth / wrapper</li>
        </ul>
        <h2>2. Associative Tone Shift</h2>
        <p>Tone also encodes grammatical possession without prepositions: combining <em>isi</em> (head) + <em>ewu</em> (goat) shifts the tonal contour to express <em>isi ewu</em> ("goat's head"), demonstrating why accurate orthography must account for both segmental consonants (Nkomigbo's 43-letter thesis) and prosodic tone.</p>""",
                },
                {
                    "slug": "dialect-continuum-and-standard-igbo-evolution",
                    "title": "From Isuama and Union Igbo to Living Central &amp; Standard Igbo",
                    "subtitle": "How regional dialects enrich contemporary literature, broadcast, and digital Igbo",
                    "order": 3,
                    "sources": "Oraka, L. N. (1983), The Foundations of Igbo Studies; Manfredi, V. (1991).",
                    "content": """<h2>1. Historical Standardization Milestones</h2>
        <p>Written Igbo evolved through Crowther's 19th-century <em>Isuama</em> primers, Archdeacon Dennis's <em>Union Igbo</em> Bible (1913), the 1961 <em>Ọnwụ Orthography</em>, and contemporary Central/Standard Igbo.</p>
        <h2>2. Living Adoption of Phonemic Corrections</h2>
        <p>Contemporary speakers across Onitsha, Owerri, Nsukka, Ngwa, Abakaliki, and Anioma retain rich aspirated, nasalized, and labialized consonants (<em>bh, gh, zh, ts, cw</em>) in daily speech—demonstrating how living usage continually informs Nkomigbo's 43-letter orthography reforms.</p>""",
                },
    ],
}


class Command(BaseCommand):
    help = "Unify the 22 canonical subjects and seed rich reference pages across Nkomigbo."

    def handle(self, *args, **options):
        canonical_slugs = {item["slug"] for item in SUBJECTS_22}

        # 1. Hide legacy duplicate subjects that have 0 pages so /subjects/ shows the clean 22 subjects
        hidden_count = 0
        for legacy in Subject.objects.exclude(slug__in=canonical_slugs):
            if Page.objects.filter(subject=legacy).count() == 0 and legacy.is_public:
                legacy.is_public = False
                legacy.save(update_fields=["is_public"])
                hidden_count += 1

        # 2. Ensure all 22 canonical subjects exist in exact group order
        subject_map = {}
        for idx, item in enumerate(SUBJECTS_22, 1):
            subj, _ = Subject.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "description": item["desc"],
                    "order": idx,
                    "is_public": True,
                },
            )
            subject_map[item["slug"]] = subj

        # 3. Seed enriched pages idempotently
        created_pages = 0
        updated_pages = 0
        for subj_slug, pages in ENRICHED_PAGES.items():
            subj = subject_map[subj_slug]
            for pdata in pages:
                _, created = Page.objects.update_or_create(
                    subject=subj,
                    slug=pdata["slug"],
                    defaults={
                        "title": pdata["title"],
                        "subtitle": pdata["subtitle"],
                        "content": pdata["content"],
                        "sources": pdata["sources"],
                        "order": pdata["order"],
                        "is_published": True,
                    },
                )
                if created:
                    created_pages += 1
                else:
                    updated_pages += 1

        # 3b. Load exported legacy pages (History, Religion, original Culture & Language Evolution)
        import json
        from pathlib import Path
        fixture_file = Path(__file__).resolve().parents[2] / "fixtures" / "legacy_pages.json"
        if fixture_file.exists():
            legacy_items = json.loads(fixture_file.read_text(encoding="utf-8"))
            for item in legacy_items:
                subj = subject_map.get(item["subject_slug"])
                if not subj:
                    continue
                _, created = Page.objects.update_or_create(
                    subject=subj,
                    slug=item["slug"],
                    defaults={
                        "title": item["title"],
                        "subtitle": item.get("subtitle", ""),
                        "content": item.get("content", ""),
                        "content_enhanced": item.get("content_enhanced", ""),
                        "sources": item.get("sources", ""),
                        "order": item.get("order", 1),
                        "is_published": True,
                    },
                )
                if created:
                    created_pages += 1
                else:
                    updated_pages += 1

        # Ensure removed duplicate stub does not reappear in language1
        Page.objects.filter(
            subject__slug="language1",
            slug="nsibidi-and-ndebe-indigenous-writing-systems",
        ).delete()

        # 4. Sync accurate page_count on all 22 subjects
        for subj in subject_map.values():
            real_count = Page.objects.filter(subject=subj, is_published=True).count()
            subj.page_count = real_count
            subj.save(update_fields=["page_count"])

        self.stdout.write(
            self.style.SUCCESS(
                f"Done: {len(subject_map)} public subjects, {hidden_count} empty legacy duplicates hidden, "
                f"{created_pages} pages created, {updated_pages} pages updated. Total published pages: {Page.objects.filter(is_published=True).count()}."
            )
        )
        
    help = "Unify the 24 canonical subjects and seed rich reference pages across Nkomigbo."