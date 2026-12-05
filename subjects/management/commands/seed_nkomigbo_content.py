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
            "slug": "nsibidi-and-ndebe-indigenous-writing-systems",
            "title": "Nsibidi and Ndebe: Indigenous and Modern Igbo Scripts",
            "subtitle": "From ancient Ekpe/Okonko ideographs to Lotanna Igwe-Odunze's syllabic script",
            "order": 1,
            "sources": "Macgregor, J. K. (1909), Some Notes on Nsibidi; Igwe-Odunze, L. (2020), Ndebe Script Documentation.",
            "content": """<h2>1. Nsibidi: Ancient Ideographic Heritage</h2>
<p><em>Nsibidi</em> is an indigenous graphic communication system used across Cross River Igbo (Arochukwu, Ohafia, Abiriba), Ejagham, and Efik societies. Inscribed on calabashes, textiles (<em>ukara</em>), walls, and bronze objects, Nsibidi encodes judicial rulings, love, unity, conflict, and sacred initiatory knowledge.</p>
<h2>2. Ndebe: Modern Phonemic-Syllabic Script</h2>
<p>Developed to represent Igbo vowel harmony and tonal distinctions directly without Latin digraph ambiguities, <em>Ndebe</em> pairs consonant-stem glyphs with vowel and tone markers, aligning closely with Nkomigbo's phonemic clarity goals.</p>""",
        },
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
