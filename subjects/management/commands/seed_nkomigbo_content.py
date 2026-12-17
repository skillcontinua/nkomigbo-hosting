# C:\hosting\nkomigbo_hosting\subjects\management\commands\seed_nkomigbo_content.py
from django.core.management.base import BaseCommand
from subjects.models import Subject, Page
from core.views import SUBJECTS_22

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
                    "content": """<h2>1. The Nature of Belief</h2>
        <p>To believe something, in the standard philosophical sense, is to take it to be the case or regard it as true. This minimal definition deliberately strips away the intensity or certainty that everyday speech often attaches to the word "belief." On this account, belief is not necessarily conscious, reflective, or deeply held; it is simply the cognitive stance of a rational agent toward a proposition.</p>
        <p>Beliefs share five core features that matter for understanding belief systems: they are largely involuntary; they aim at truth; they are responsive to evidence; they strive toward internal coherence; and they come in <b>degrees</b> (confidence is a spectrum, not merely a binary switch). A <b>belief system</b> is therefore not just a list of claims, but an integrated, degree-graded framework through which a person or community navigates reality.</p>
        <p>In religion and metaphysics, belief systems organize answers about ultimate reality along two primary axes: (1) the number and nature of divine entities, and (2) the relationship between the divine and the cosmos.</p>

        <h2>2. The Spectrum of Theism</h2>

        <h3>2.1 Monotheism</h3>
        <p><b>Monotheism</b> is the belief in a single, exclusive deity who is personal, ultimate, and uniquely worthy of worship—exemplified by Judaism, Christianity, Islam, ancient Egyptian Atenism, and certain strands of Zoroastrianism. Its philosophical power lies in unifying existence, providence, and moral law in one Ground. Its sharpest tension is the <b>problem of evil</b>: if God is both omnipotent and perfectly good, why does suffering exist?</p>

        <h3>2.2 Classical Theism (Distinct from Broad Monotheism)</h3>
        <p>In philosophical theology, <b>theism</b> designates a specific conception of God as the single, personal Ground of the universe—<b>both transcendent and immanent</b>: sovereign over creation yet actively working within it. It differs from deism (transcendence without active involvement) and pantheism (immanence without distinction).</p>

        <h3>2.3 Henotheism and Monolatry</h3>
        <p><b>Henotheism</b> acknowledges a supreme deity (or a plurality of lesser spiritual powers) while devoting primary reverence to one supreme God. <b>Monolatry</b> goes a step further, permitting belief that other deities exist while insisting that a community worship only one. These categories are essential for understanding ancient Near Eastern traditions as well as many African indigenous cosmologies—including Igbo concepts of <em>Chukwu</em> alongside <em>Alusi</em> and ancestors.</p>

        <h3>2.4 Polytheism</h3>
        <p><b>Polytheism</b> affirms a plurality of distinct gods, each with its own domain, character, and sphere of influence—as seen in classical Greek, Roman, Mesopotamian, Norse, and many Hindu and East Asian traditions. Rather than a "primitive" stage, polytheism offers a coherent way to explain the diversity of human experience and diffuses the monotheistic problem of evil, since no single deity is unlimited. Its philosophical tension is <b>ultimacy</b>: if each god is limited by others, none is truly absolute.</p>

        <h3>2.5 Pantheism</h3>
        <p><b>Pantheism</b> (Greek <em>pan</em> + <em>theos</em>, "all is God") holds that God and Nature are identical. Articulated rigorously by Baruch Spinoza—and echoed in the Upanishads, Daoist metaphysics, and Stoicism—pantheism sees mind and matter as attributes of one infinite substance. Its tension is <b>moral distinction</b>: if everything is divine, drawing a sharp ontological line between good and evil becomes difficult.</p>

        <h3>2.6 Panentheism</h3>
        <p><b>Panentheism</b> (<em>pan</em> + <em>en</em> + <em>theos</em>, "all-in-God") positions itself between classical theism and pantheism. The cosmos exists <em>within</em> God, yet God is more than the cosmos—an asymmetric relationship often illustrated by how winds move through open space without confining space itself. Found in the <em>Bhagavad-Gita</em>, Christian mysticism, Kabbalah, Sufism, and process theology, panentheism preserves both transcendence and intimacy while facing the challenge of defining "in" with conceptual precision.</p>

        <h2>3. Beyond the Theistic Spectrum</h2>

        <h3>3.1 Dualism</h3>
        <p><b>Dualism</b> posits two co-eternal, opposing principles—such as Good and Evil or Spirit and Matter (seen in classical Zoroastrianism, Manichaeism, and Gnostic schools). It takes evil seriously as a real, positive force rather than a mere absence of good, but at the cost of unity: if evil is eternal, final redemption becomes harder to secure.</p>

        <h3>3.2 Deism</h3>
        <p><b>Deism</b> affirms a Creator or First Cause who designs the cosmos and sets natural laws in motion, then steps back without ongoing miracles or special revelation. Prominent during the Enlightenment, deism preserves rational order and transcendence at the cost of personal providence and relationship.</p>

        <h3>3.3 Atheism and Nonbelief</h3>
        <p><b>Atheism</b> rejects the existence of gods and takes multiple forms—including academic atheists, activist atheists, antitheists (who critique religion directly), non-theists (who simply lack belief), and ritual atheists (who participate in traditions for community value). Grounded in naturalism, materialism, or skepticism, atheism argues that nature requires no divine hypothesis—while placing full responsibility for meaning and ethics on human agents.</p>

        <h3>3.4 Agnosticism, Apatheism, and Ignosticism</h3>
        <p><b>Agnosticism</b> is primarily a claim about <em>knowledge</em>: the existence of God is unknown or unknowable, warranting suspended judgment (either provisionally pending evidence or as a principled limit of human reason). Related stances include <b>apatheism</b> (pragmatic indifference to whether deities exist) and <b>ignosticism</b> (the view that the question cannot even be answered until the word "God" is defined clearly).</p>

        <h2>4. Comparative Overview Matrix</h2>
        <table style="width:100%;border-collapse:collapse;margin:16px 0;font-size:0.92rem">
          <thead>
            <tr style="background:#0a4a3a;color:#fff;text-align:left">
              <th style="padding:10px;border:1px solid #d1fae5">Position</th>
              <th style="padding:10px;border:1px solid #d1fae5">What Is Ultimate?</th>
              <th style="padding:10px;border:1px solid #d1fae5">Primary Insight</th>
              <th style="padding:10px;border:1px solid #d1fae5">Core Tension</th>
            </tr>
          </thead>
          <tbody>
            <tr><td style="padding:8px;border:1px solid #e2e8f0"><b>Monotheism / Theism</b></td><td style="padding:8px;border:1px solid #e2e8f0">One personal God</td><td style="padding:8px;border:1px solid #e2e8f0">Unity of truth &amp; moral order</td><td style="padding:8px;border:1px solid #e2e8f0">Problem of evil</td></tr>
            <tr style="background:#f8fafc"><td style="padding:8px;border:1px solid #e2e8f0"><b>Henotheism</b></td><td style="padding:8px;border:1px solid #e2e8f0">One supreme God over lesser powers</td><td style="padding:8px;border:1px solid #e2e8f0">Balances unity with local mediation</td><td style="padding:8px;border:1px solid #e2e8f0">Boundary of devotion</td></tr>
            <tr><td style="padding:8px;border:1px solid #e2e8f0"><b>Polytheism</b></td><td style="padding:8px;border:1px solid #e2e8f0">Many distinct deities</td><td style="padding:8px;border:1px solid #e2e8f0">Honors diversity of experience</td><td style="padding:8px;border:1px solid #e2e8f0">No single absolute</td></tr>
            <tr style="background:#f8fafc"><td style="padding:8px;border:1px solid #e2e8f0"><b>Pantheism</b></td><td style="padding:8px;border:1px solid #e2e8f0">God = Nature / Reality</td><td style="padding:8px;border:1px solid #e2e8f0">Total sacredness of the cosmos</td><td style="padding:8px;border:1px solid #e2e8f0">Blurring good vs. evil</td></tr>
            <tr><td style="padding:8px;border:1px solid #e2e8f0"><b>Panentheism</b></td><td style="padding:8px;border:1px solid #e2e8f0">Cosmos exists <em>in</em> God</td><td style="padding:8px;border:1px solid #e2e8f0">Transcendence + intimacy</td><td style="padding:8px;border:1px solid #e2e8f0">Defining "inclusion"</td></tr>
            <tr style="background:#f8fafc"><td style="padding:8px;border:1px solid #e2e8f0"><b>Dualism</b></td><td style="padding:8px;border:1px solid #e2e8f0">Two opposing eternal forces</td><td style="padding:8px;border:1px solid #e2e8f0">Takes evil seriously</td><td style="padding:8px;border:1px solid #e2e8f0">Redemption &amp; unity</td></tr>
            <tr><td style="padding:8px;border:1px solid #e2e8f0"><b>Deism</b></td><td style="padding:8px;border:1px solid #e2e8f0">Non-intervening Creator</td><td style="padding:8px;border:1px solid #e2e8f0">Reconciles order &amp; science</td><td style="padding:8px;border:1px solid #e2e8f0">Absence of providence</td></tr>
            <tr style="background:#f8fafc"><td style="padding:8px;border:1px solid #e2e8f0"><b>Atheism</b></td><td style="padding:8px;border:1px solid #e2e8f0">Nature alone</td><td style="padding:8px;border:1px solid #e2e8f0">Natural sufficiency &amp; autonomy</td><td style="padding:8px;border:1px solid #e2e8f0">Grounding objective meaning</td></tr>
            <tr><td style="padding:8px;border:1px solid #e2e8f0"><b>Agnosticism</b></td><td style="padding:8px;border:1px solid #e2e8f0">Unknown / unknowable</td><td style="padding:8px;border:1px solid #e2e8f0">Epistemic humility</td><td style="padding:8px;border:1px solid #e2e8f0">Inconclusive stance</td></tr>
          </tbody>
        </table>

        <h2>5. Where Does Igbo Cosmology Sit on This Spectrum?</h2>
        <p>Traditional Igbo worldview resists being forced neatly into European labels like "polytheism" or "animism." Scholars such as E. Bolaji Idowu and Emefie Ikenga-Metuh describe it as a form of <b>diffused monotheism</b> or <b>relational panentheism</b>:</p>
        <ul>
          <li><b>Chukwu / Chineke (Supreme Source):</b> One ultimate creative Ground—never represented by an idol or confined to a single shrine.</li>
          <li><b>Personal Chi (Immanent Spark):</b> Every individual carries a unique divine portion, making the relationship with ultimate reality both deeply personal and co-creative (<em>Onye kwe, Chi ya ekwe</em>).</li>
          <li><b>Alusi &amp; Ndị Ichịe (Mediating Forces):</b> Spiritual agents and honored ancestors govern ecological and moral domains under <em>Ala</em> (the Earth) and <em>Omenala</em>, echoing aspects of henotheistic mediation without displacing the supremacy of Chukwu.</li>
        </ul>

        <h2>6. Conclusion: Belief Systems as Existential Orientations</h2>
        <p>The spectrum of belief systems is not a ladder from error to truth, nor a progression from primitive to advanced. Each position is a lived existential posture—trust and submission (monotheism), negotiation and balance (polytheism and henotheism), identification and contemplation (pantheism), participation and communion (panentheism), or autonomy and responsibility (atheism).</p>
        <p>The philosophical task—and Nkomigbo's goal in this Belief section—is not to declare a hasty winner, but to understand the internal logic of each worldview, the insights it preserves, and the costs it incurs.</p>""",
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
                    "title": "Dibia Guilds (Afa, Ọgwụ, Aja) and Comparative Esoteric Systems",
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
                    "slug": "hermeticism-kabbalah-and-comparative-symbolism",
                    "title": "Comparative Esoterism: Hermetic, Eastern, and African Parallels",
                    "subtitle": "Shared concepts of correspondence, breath, initiation, and inner discipline",
                    "order": 4,
                    "sources": "Comparative Mysticism &amp; African Philosophy Archives.",
                    "content": """<h2>1. Principle of Correspondence</h2>
        <p>The Hermetic axiom <em>"as above, so below"</em> echoes the Igbo balance between <em>Ala Mmụọ</em> (spirit realm) and <em>Ụwa</em> (visible world), where physical harmony mirrors spiritual integrity.</p>
        <h2>2. Initiatory Discipline</h2>
        <p>Across <em>Dibia</em> training, Eastern contemplative lineages, and classical Mediterranean mysteries, esoteric knowledge emphasizes ethical restraint, silence, and direct experiential insight.</p>""",
                },
                {
                    "slug": "dream-interpretation-ogbanje-and-liminal-states",
                    "title": "Dreams (Nrọ), Intuition, and Liminal States in Igbo Thought",
                    "subtitle": "Understanding spiritual messages, discernment, and psychological balance",
                    "order": 5,
                    "sources": "Achebe, C. (1975); Metuh, E. I. (1981), God and Man in African Religion.",
                    "content": """<h2>1. Dreams as Communication</h2>
        <p>In traditional Igbo worldview, vivid dreams (<em>nrọ</em>) are evaluated carefully within family and <em>Dibia</em> counsel as possible reflections of inner state, unfinished obligations, or intuitive warning.</p>
        <h2>2. Discernment and Balance</h2>
        <p>Classical elders distinguished genuine spiritual insight from anxiety or physical fatigue—combining observation, herbal care, and community dialogue.</p>""",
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