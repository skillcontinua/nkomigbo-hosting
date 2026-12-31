# subjects/management/commands/seed_data/domain2_language.py

IGU_AFO_MANIFEST_PATH = "subjects/_manifest_igu_afo.json"

TRACK_LABELS = {
    "word": "Word · Orthography & Grammar",
    "number": "Number · Counting & Ịgụ Afọ",
    "reference": "Reference · Dictionary & Glossaries",
}

LANGUAGE_PAGES = {
    "language1": [
        {
            "slug": "onu-ogugu-igbo-counting-and-vigecimal-mathematics",
            "title": "Ọnụ Ọgụgụ: Traditional Igbo Counting, Base-20 Arithmetic, and Record Keeping",
            "subtitle": "Otu, Iri, Ogu (20), Nnu (400), and tally systems in commerce and calendar reckoning",
            "track": "number",
            "manifest_ref": IGU_AFO_MANIFEST_PATH,
            "order": 3,
            "sources": "Zaslavsky, C. (1973), Africa Counts: Number and Pattern in African Cultures; Nkomigbo manifest: subjects/_manifest_igu_afo.json.",
            "content": """<h2>1. Vigesimal (Base-20) Architecture</h2>
        <p>Classical Igbo numeration builds on <b>10 (<em>Iri</em>)</b>, <b>20 (<em>Ogu</em>)</b>, and <b>400 (<em>Nnu</em> = 20 × 20)</b>, allowing rapid mental grouping of cowries, yams, and market days without positional zeros:</p>
        <ul>
          <li><b>1–10:</b> Otu, Abụọ, Atọ, Anọ, Ise, Isii, Asaa, Asatọ, Itoolu, Iri.</li>
          <li><b>20 &amp; 40:</b> Ogu (20), Ogu abụọ (40).</li>
          <li><b>400 &amp; 8,000:</b> Nnu (400), Nnu iri abụọ (8,000).</li>
        </ul>
        <h2>2. Record Keeping, Calendar Reckoning &amp; Adaptive Modernization</h2>
        <p>Merchants tracked debts with knotted cords, chalk tally strokes (<em>nzu</em>), and cowrie bundles. Modern decimal adaptations (<em>Narị</em> = 100, <em>Puku</em> = 1,000, <em>Nde</em> = 1,000,000) standardized Igbo arithmetic for contemporary banking and education while preserving <em>Ogu</em> in proverb and ritual speech.</p>
        <p><strong>Ịgụ Afọ &amp; Calendar Link:</strong> Cross-referenced with <code>subjects/_manifest_igu_afo.json</code>, <a href="/amuzhi/">13-Month Amuzhi Calendar</a>, and <a href="/subjects/odinala/">Ọdịnàlà</a>.</p>""",
        },
    ],
    "lang2": [
        {
            "slug": "igbo-alphabet-and-orthography-foundations",
            "title": "Mkpụrụ Edemede: Igbo Alphabet Inventory and Orthography Foundations",
            "subtitle": "Standard Onwụ 36-letter inventory, 43-letter thesis extensions, digraphs, and diacritic discipline",
            "track": "word",
            "order": 1,
            "sources": "Onwụ Orthography Committee (1961); Emenanjo, E. N. (1978).",
            "content": """<h2>1. Inventory Scope</h2>
        <p>Standard Igbo writing builds on the <b>Onwụ</b> orthography while archival research in Nkomigbo tracks extended grapheme sets (including 43-letter thesis conventions) for historical and dialectal fidelity.</p>
        <h2>2. Digraphs and Sub-Dots</h2>
        <p>Co-articulated labial-velars (<b>gb, kp, kw, gw</b>), palatalized/nasal units (<b>ny, nw, ch, sh</b>), and sub-dotted vowels (<b>ị, ọ, ụ</b>) must stay intact during normalization and search.</p>""",
        },
        {
            "slug": "igbo-vowels-and-vowel-classes",
            "title": "Ụdaume: Vowel Classes, ATR Polarity, and Syllabic Nasals",
            "subtitle": "Eight-vowel division, articulatory types, and syllabic nasal behavior in word roots",
            "track": "word",
            "order": 2,
            "sources": "Williamson, K. (1972); Emenanjo, E. N. (1978).",
            "content": """<h2>1. Core Vowel Classes</h2>
        <p>Igbo distinguishes <b>+ATR</b> (<em>i, e, o, u</em>) and <b>-ATR</b> (<em>ị, a, ọ, ụ</em>) vowel sets that govern affix selection across verbs and nominals.</p>
        <h2>2. Syllabic Nasals</h2>
        <p>Nasals (<b>m, n, ṅ</b>) can carry tone as independent syllabic units in pronouns, prefixes, and reduplicated forms.</p>""",
        },
        {
            "slug": "igbo-consonants-types-and-groupings",
            "title": "Mgbochiume: Consonant Types, Aspiration, and Word Groupings",
            "subtitle": "Plosives, fricatives, affricates, labial-velars, H-effect contrasts, and allowable clusters",
            "track": "word",
            "order": 3,
            "sources": "Green, M. M. &amp; Igwe, G. E. (1963); Nkomigbo H-Effect Archive.",
            "content": """<h2>1. Functional Consonant Types</h2>
        <p>Consonants group by place and manner—stops, fricatives, affricates, sonorants, and doubly articulated labial-velars—shaping both lexical roots and morphophonemic alternations.</p>
        <h2>2. Groupings and Contrasts</h2>
        <p>Track consonant groupings alongside minimal-pair contrasts (including aspiration / H-effect notes) before applying harmony and clause syntax.</p>""",
        },
        {
            "slug": "igbo-vowel-harmony-nkwekorita-udaume",
            "title": "Nkwekọrịta Ụdaume: The Eight-Vowel Harmony System in Living Speech",
            "subtitle": "Light (ATR-) vs. Heavy (ATR+) vowel sets governing affixes and verb conjugation",
            "track": "word",
            "order": 5,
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
            "track": "word",
            "order": 6,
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
            "track": "reference",
            "order": 7,
            "sources": "Oraka, L. N. (1983), The Foundations of Igbo Studies; Manfredi, V. (1991).",
            "content": """<h2>1. Historical Standardization Milestones</h2>
        <p>Written Igbo evolved through Crowther's 19th-century <em>Isuama</em> primers, Archdeacon Dennis's <em>Union Igbo</em> Bible (1913), the 1961 <em>Ọnwụ Orthography</em>, and contemporary Central/Standard Igbo.</p>
        <h2>2. Living Adoption of Phonemic Corrections</h2>
        <p>Contemporary speakers across Onitsha, Owerri, Nsukka, Ngwa, Abakaliki, and Anioma retain rich aspirated, nasalized, and labialized consonants (<em>bh, gh, zh, ts, cw</em>) in daily speech—demonstrating how living usage continually informs Nkomigbo's 43-letter orthography reforms.</p>""",
        },
    ],
}


def get_lang2_track_map() -> dict[str, dict[str, str]]:
    out = {}
    for item in LANGUAGE_PAGES.get("lang2", []):
        key = item.get("track", "reference")
        out[item["slug"]] = {
            "key": key,
            "label": TRACK_LABELS.get(key, "Reference"),
        }
    return out