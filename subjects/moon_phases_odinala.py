# C:\hosting\nkomigbo_hosting\subjects\moon_phases_odinala.py

MOON_PHASES_OVERVIEW = {
    "title": "Moon Phases & Ọnwa",
    "observation_standard": "naked-eye",
    "hero_image_static": "odinala/moon-phases/cycle-overview.svg",
    "synodic_length": "29 days, 12 hours, 44 minutes (~29.53 days) reference average",
    "counting_note": (
        "Primary standard: human-eye observation from the compound. Both the Dark Moon "
        "and Full Moon span about 3 nights to the eye. The 3rd (last) night of the Dark "
        "Moon is the New Moon threshold—still invisible to humans. The proclaimed "
        "first-moon / moon-sighting opens on the first evening after that New Moon night. "
        "Near Nigeria's latitude, crescents often lie tilted or on their back like a boat."
    ),
    "terminology_rule": (
        "Keep 'Dark Moon' (the ~3 invisible nights) strictly distinct from 'Last Quarter' "
        "(the half-lit waning moon). Treat 'new moon' as the unlit 3rd-night threshold "
        "and 'first-moon / moon-sighting' as the first visible crescent evening after it."
    ),
    "calendar_caveat": (
        "Traditional 28-day, 13-month descriptions (and festival markers like Ọnwa asaa) "
        "are schematic or town-specific frameworks and vary across Igboland; keep them "
        "distinct from astronomical synodic timings."
    ),
}

MOON_PHASES = {
    "new-moon": {
        "phase_label": "Dark Moon (New Moon Threshold)",
        "lit_portion": "0% (invisible)",
        "nature": "Observational window (~3 dark nights)",
        "approx_nights": "Nights 1–3 of darkness (Night 3 = New Moon threshold)",
        "sky_direction": "Absent from night sky; solar glare",
        "sky_cue": (
            "Moon remains hidden from naked-eye view across all ~3 dark nights. "
            "Night 3 is the New Moon threshold—unseen by humans—before the cycle turns. "
            "Do not call this 'last moon'."
        ),
        "igbo_notes": (
            "Quiet threshold and prelude before proclaimed sighting; Ọma / Ọmagba "
            "maternal-origin associations appear in specific accounts and require town-level verification."
        ),
        "global_comparative": "Rest, concealment, sowing intention, and rebirth (e.g., Congo renewal greeting).",
        "practice_notes": "Restraint, listening, and preparation; hold public proclamation until sighting.",
        "image_static": "odinala/moon-phases/new-moon.svg",
        "status": "Draft",
    },
    "waxing-crescent": {
        "phase_label": "Waxing Crescent (First-Moon Sighting)",
        "lit_portion": "Thin sliver -> <50%",
        "nature": "Observed span (~4–5 nights)",
        "approx_nights": "Night after New Moon (proclaimed sighting) onward",
        "sky_direction": "Low in the west after sunset",
        "sky_cue": (
            "First-moon / moon-sighting proclaimed by humans occurs on the first evening "
            "after the 3rd-night New Moon threshold; often tilted or boat-like near Nigeria's "
            "equator, sometimes with faint earthshine."
        ),
        "igbo_notes": "Visible calendar renewal; communal sighting anchors forward planning.",
        "global_comparative": "Growth, sowing, and initiating ventures (European folklore, Masai and Baganda greetings).",
        "practice_notes": "Committing to clear intentions and early-stage work once sighted.",
        "image_static": "odinala/moon-phases/waxing-crescent.svg",
        "status": "Draft",
    },
    "first-quarter": {
        "phase_label": "First Quarter (Half Moon)",
        "lit_portion": "50% visible face",
        "nature": "Observed hinge (~1 night)",
        "approx_nights": "Mid-waxing hinge",
        "sky_direction": "High at sunset; sets near midnight",
        "sky_cue": "Visually a half moon (one quarter of orbit); sharp terminator marking the climb.",
        "igbo_notes": "Regional field notes pending verification.",
        "global_comparative": "Decision point, momentum, and meeting friction directly.",
        "practice_notes": "Course correction and structural follow-through.",
        "image_static": "odinala/moon-phases/first-quarter.svg",
        "status": "Draft",
    },
    "waxing-gibbous": {
        "phase_label": "Waxing Gibbous",
        "lit_portion": ">50% -> nearly full",
        "nature": "Observed span (~4–5 nights)",
        "approx_nights": "Pre-full build",
        "sky_direction": "Afternoon into evening sky",
        "sky_cue": "Swelling dome gaining noticeable brightness night by night.",
        "igbo_notes": "Regional field notes pending verification.",
        "global_comparative": "Development, refinement, and approaching harvest.",
        "practice_notes": "Sustained effort, editing, and readying communal commitments.",
        "image_static": "odinala/moon-phases/waxing-gibbous.svg",
        "status": "Draft",
    },
    "full-moon": {
        "phase_label": "Full Moon Window",
        "lit_portion": "~98–100% visible disc",
        "nature": "Observational window (~3 bright nights)",
        "approx_nights": "3 nights (rise ~sunset, set ~sunrise)",
        "sky_direction": "Opposite horizon at dusk; overhead midnight",
        "sky_cue": (
            "First full-looking night, peak middle night, and final full-looking night; "
            "strong compound shadows before waning gibbous is unmistakable."
        ),
        "igbo_notes": (
            "In Nsukka Adada masquerade iconography, eight circles represent the full "
            "moon—care, calmness, and tenderness rather than harsh force."
        ),
        "global_comparative": "Peak, harvest, completeness, and auspiciousness (Greek/British marriage lore, Hervey Islands planting).",
        "practice_notes": "Thanksgiving, visibility, gathering, and honoring completed cycles.",
        "image_static": "odinala/moon-phases/full-moon.svg",
        "status": "Draft",
    },
    "waning-gibbous": {
        "phase_label": "Waning Gibbous",
        "lit_portion": "Receding from full -> >50%",
        "nature": "Observed span (~4–5 nights)",
        "approx_nights": "Post-full descent",
        "sky_direction": "Rises later at night; lingers into morning",
        "sky_cue": "Shadow visibly peels back from the illuminated edge.",
        "igbo_notes": "Regional field notes pending verification.",
        "global_comparative": "Sharing, dissemination, and gratitude.",
        "practice_notes": "Distributing what was gathered and teaching/passing on notes.",
        "image_static": "odinala/moon-phases/waning-gibbous.svg",
        "status": "Draft",
    },
    "last-quarter": {
        "phase_label": "Last (Third) Quarter",
        "lit_portion": "Opposite 50% visible face",
        "nature": "Observed hinge (~1 night)",
        "approx_nights": "Mid-waning hinge",
        "sky_direction": "Rises near midnight; visible in morning",
        "sky_cue": "Mirror half-lit hinge; distinct from the invisible Dark Moon nights.",
        "igbo_notes": "Regional field notes pending verification.",
        "global_comparative": "Assessment, caution, and release (Scottish Highlanders and Southern African cautionary lore).",
        "practice_notes": "Auditing obligations, pruning excess, and exercising caution.",
        "image_static": "odinala/moon-phases/last-quarter.svg",
        "status": "Draft",
    },
    "waning-crescent": {
        "phase_label": "Waning Crescent",
        "lit_portion": "<50% -> fading thread",
        "nature": "Observed span (~4–5 nights)",
        "approx_nights": "Pre-darkness fade",
        "sky_direction": "Low in the east before sunrise",
        "sky_cue": "Thinning arc retreating into morning glare before the ~3-night Dark Moon returns.",
        "igbo_notes": "Closing of the visible cycle before the quiet threshold.",
        "global_comparative": "Retreat, purification, reflection, and preparation for renewal (Balsamic/dark-moon framing).",
        "practice_notes": "Closing accounts, rest, and clearing space for the next sighting.",
        "image_static": "odinala/moon-phases/waning-crescent.svg",
        "status": "Draft",
    },
}

MOON_SIGNIFICANCE = {
    "economic": {
        "title": "Economic Significance",
        "summary": "Market cycles, harvest pacing, storage readiness, and resource allocation under Ọnwa.",
        "highlights": [
            "Communal sighting anchors forward planning without conflating town calendars with synodic averages.",
            "Bright Full Moon windows favor evening transport, gathering, and exchange where visibility is safe.",
            "Dark Moon thresholds favor accounting, tool maintenance, and withholding new public commitments.",
        ],
    },
    "social": {
        "title": "Social Significance",
        "summary": "Compound gatherings, kinship coordination, restraint, and shared public etiquette.",
        "highlights": [
            "First-moon sighting marks communal renewal and shared awareness across households.",
            "Quarter hinges act as check-ins for obligations, disputes, and course corrections.",
            "Waning phases encourage passing on notes, sharing surplus, and closing open accounts.",
        ],
    },
    "spiritual": {
        "title": "Spiritual Significance",
        "summary": "Ọdịnala thresholds, reverence, and town-verifiable iconography.",
        "highlights": [
            "3-night Dark Moon (Night 3 = New Moon threshold) remains unseen; avoid calling it 'last moon'.",
            "3-night Full Moon window carries calm visibility (e.g., Nsukka Adada eight-circle full-moon motif).",
            "Keep town-specific names (such as Ọma / Ọmagba or Ọnwa asaa markers) explicitly tagged for verification.",
        ],
    },
}

MOON_VOCATIONS = {
    "farmers": {
        "label": "Farmers & Cultivators",
        "focus": "Soil prep, planting windows, weeding, and harvest timing",
        "by_phase": {
            "new-moon": "Rest, clearing boundaries, and planning seed stock during the 3-night dark window.",
            "waxing-crescent": "Early-stage field commitments and light initial work after proclaimed sighting.",
            "first-quarter": "Structural follow-through, ridging, and checking moisture/pest pressure.",
            "waxing-gibbous": "Sustained tending and readying labor for peak harvest.",
            "full-moon": "Harvesting, bundling, and evening transport under strong compound light.",
            "waning-gibbous": "Distributing shares, drying/curing, and recording yield notes.",
            "last-quarter": "Auditing tools, pruning excess growth, and repairing fences.",
            "waning-crescent": "Closing accounts and resting fields before the next dark threshold.",
        },
    },
    "fishermen": {
        "label": "Fishermen & River/Coast Workers",
        "focus": "Tidal range, night visibility, net care, and landing safety",
        "by_phase": {
            "new-moon": "Net mending, gear repair, and avoiding low-visibility hazards during solar glare/darkness.",
            "waxing-crescent": "Short coastal/river runs after sighting; watch tilted evening crescents and swells.",
            "first-quarter": "Mid-cycle gear checks and adjusting launch windows to local currents.",
            "waxing-gibbous": "Preparing traps and staging crews ahead of spring/peak tides.",
            "full-moon": "High-visibility night work where town tide tables permit; strong shore markers.",
            "waning-gibbous": "Salting, smoking, and sharing catches while retiring gear in rotation.",
            "last-quarter": "Caution on crossings; inspect hulls and lines.",
            "waning-crescent": "Stand-down, cleaning, and pre-sighting readiness.",
        },
    },
    "healers": {
        "label": "Healers & Herbalists",
        "focus": "Harvesting ethics, drying/potency notes, rest, and consultation pacing",
        "by_phase": {
            "new-moon": "Quiet listening, restraint, and compounding notes—no rushed public proclamations.",
            "waxing-crescent": "Initiating gentle regimens and documenting fresh-cycle observations.",
            "first-quarter": "Mid-course review with patients/households; adjust dosage or rest.",
            "waxing-gibbous": "Refining preparations and organizing storage before peak nights.",
            "full-moon": "Observation and gathering only where local lineage rules permit; emphasize calm care.",
            "waning-gibbous": "Teaching apprentices, sharing remedies, and logging outcomes.",
            "last-quarter": "Clearing stale stock, auditing boundaries, and advising caution.",
            "waning-crescent": "Recovery, purification framing, and preparing for renewal.",
        },
    },
    "others": {
        "label": "Traders, Artisans & Elders",
        "focus": "Market cadence, craft finishing, archival notes, and civic memory",
        "by_phase": {
            "new-moon": "Internal ledger work and restraint; keep town-level claims marked as unverified until sourced.",
            "waxing-crescent": "Launching new series or announcements once the moon is sighted.",
            "first-quarter": "Quality checkpoints and supplier alignment.",
            "waxing-gibbous": "Batch finishing and packaging for peak demand.",
            "full-moon": "Community gatherings, performances, and visible patronage.",
            "waning-gibbous": "Disseminating monographs, cross-references, and oral histories.",
            "last-quarter": "Pruning scope, retiring outdated templates, and backing up archives.",
            "waning-crescent": "Quiet synthesis ahead of the next Ọnwa cycle.",
        },
    },
}

# Add or merge into C:\hosting\nkomigbo_hosting\subjects\moon_phases_odinala.py

MOON_PHASE_NOTES_ENRICHED = {
    "new-moon": {
        "verification_status": "Draft - compound oral verification pending",
        "regional_caveat": "Dark-moon naming (e.g., Ọnwa gbara ọchịchịrị / Ọjị Ọgbị motifs) varies across clans; verify town-specific idioms before publishing as pan-Igbo.",
        "town_citations": [
            {"scope": "Nsukka / Northern Igbo belt", "note": "Field check pending for local dark-night market restrictions."},
            {"scope": "Onitsha / Nri-Awka corridor", "note": "Field check pending for ritual/calendar transition terminology."},
        ],
    },
    "waxing-crescent": {
        "verification_status": "Draft - compound oral verification pending",
        "regional_caveat": "First-sighting credit differs between horizon-clear compounds and forested river valleys; log observer date and town.",
        "town_citations": [
            {"scope": "Owerri / Mbaitoli axis", "note": "Field check pending for early-moon agricultural framing."},
        ],
    },
    "first-quarter": {
        "verification_status": "Draft - compound oral verification pending",
        "regional_caveat": "Half-lit evening work windows are practical cues rather than uniform statutory rules across towns.",
        "town_citations": [
            {"scope": "Orlu / Okigwe zone", "note": "Field check pending for lineage-specific labor schedules."},
        ],
    },
    "waxing-gibbous": {
        "verification_status": "Draft - compound oral verification pending",
        "regional_caveat": "Labeling of pre-full nights (including Ọma / Ọmagba references) requires town-by-town attestation.",
        "town_citations": [
            {"scope": "Nri / Aguleri reference area", "note": "Field check pending for festival-prep cross-checks."},
        ],
    },
    "full-moon": {
        "verification_status": "Draft - 3-night visual window under review",
        "regional_caveat": "Naked-eye 3-night fullness aligns with evening gatherings and travel; confirm local naming for peak night vs. shoulders.",
        "town_citations": [
            {"scope": "Central Igboland (general)", "note": "Oral evening-play and moonlight-assembly framing; attach elder/archive source IDs."},
        ],
    },
    "waning-gibbous": {
        "verification_status": "Draft - compound oral verification pending",
        "regional_caveat": "Post-full harvest/processing notes vary by crop calendar and rainfall belt.",
        "town_citations": [
            {"scope": "Abakaliki / Ebonyi belt", "note": "Field check pending for yam/rice curing workflows."},
        ],
    },
    "last-quarter": {
        "verification_status": "Draft - compound oral verification pending",
        "regional_caveat": "Late-rising half-moon favors pre-dawn logistics only where security and path conditions permit.",
        "town_citations": [
            {"scope": "Ngwa / Aba corridor", "note": "Field check pending for trade-route timing notes."},
        ],
    },
    "waning-crescent": {
        "verification_status": "Draft - compound oral verification pending",
        "regional_caveat": "Treat Ọnwa asaa and late-cycle cautions as comparative notes until town elders confirm local usage.",
        "town_citations": [
            {"scope": "Riverine / Delta-edge Igbo", "note": "Field check pending for tidal-lag vs. lunar-age distinctions."},
        ],
    },
}

MOON_VOCATIONS_ENRICHED = {
    "farmers": {
        "label": "Farmers & Agrarian Stewards",
        "focus": "Soil prep, clearing, planting, weeding, and post-harvest drying under naked-eye light.",
        "regional_note": "Upland loam and floodplains shift planting windows by weeks; pair moon phase with rain onset.",
        "by_phase": {
            "new-moon": "Draft: Plan clearing boundaries, tool maintenance, and seed sorting indoors; avoid unlit field hazards.",
            "waxing-crescent": "Draft: Begin light nursery/bed prep where early-evening visibility is confirmed.",
            "first-quarter": "Draft: Ridge, mulch, and transplant hardy crops; coordinate group labor (ọrụ igwe) if customary.",
            "waxing-gibbous": "Draft: Weed active plots and stake climbers while dusk-to-evening light supports inspection.",
            "full-moon": "Draft: Handle late-evening transport, winnowing prep, and community harvest coordination.",
            "waning-gibbous": "Draft: Prioritize tuber/grain curing, barn ventilation, and pest checks.",
            "last-quarter": "Draft: Clear drainage channels and repair fencing ahead of the next cycle.",
            "waning-crescent": "Draft: Audit storage moisture, record yields, and rest soil/equipment (verification pending).",
        },
    },
    "fishermen": {
        "label": "Fishermen & River/Coastal Crews",
        "focus": "Night/day launch safety, gear repair, and separating lunar light from local tide tables.",
        "regional_note": "Riverine currents and delta tides (Bonny, Opobo, Brass, Calabar, etc.) lag local bathymetry—never substitute moon phase for hydrographic charts.",
        "by_phase": {
            "new-moon": "Draft: Dock-side net mending and hull caulking; treat pitch-dark launches as high-risk without navigation lights.",
            "waxing-crescent": "Draft: Short nearshore runs with clear weather windows; verify current set before crossing bars.",
            "first-quarter": "Draft: Trap checks and gear rigging; log catch vs. water clarity for local comparison.",
            "waxing-gibbous": "Draft: Extended evening line work only where swell and visibility remain predictable.",
            "full-moon": "Draft: Strong night visibility for transit, but watch for altered surface/feeding behavior by species.",
            "waning-gibbous": "Draft: Smoking, salting, and drying catch; inspect paddles, ropes, and outboard spares.",
            "last-quarter": "Draft: Morning-shift adjustments; cross-check local tide gauges before bar crossings.",
            "waning-crescent": "Draft: Full overhaul of nets, floats, and safety gear; document oral elders' caveats (verification pending).",
        },
    },
    "healers": {
        "label": "Healers & Herbal Practitioners",
        "focus": "Botanical harvesting ethics, lineage attribution, and drying/compounding hygiene.",
        "regional_note": "Mark every remedy note with lineage, town source, and verification status; keep clinical/safety disclaimers prominent.",
        "by_phase": {
            "new-moon": "Draft: Inventory bark, root, and resin stocks; confirm source provenance and ethical harvest limits.",
            "waxing-crescent": "Draft: Gather leaf/shoot samples only from vetted, uncontaminated sites with proper drying racks.",
            "first-quarter": "Draft: Prepare decoction notes, dosage logs, and patient follow-up schedules.",
            "waxing-gibbous": "Draft: Standardize grinding, straining, and labeling to prevent mix-ups.",
            "full-moon": "Draft: Community health education and restocking non-perishable supplies; avoid unverified claims.",
            "waning-gibbous": "Draft: Cure roots/seeds in dry, shaded storage; audit expiration and contamination controls.",
            "last-quarter": "Draft: Peer review of case notes and apprenticeship teaching materials.",
            "waning-crescent": "Draft: Archive field recordings and flag contested claims as unverified (verification pending).",
        },
    },
    "elders_traders": {
        "label": "Elders, Arbitrators & Traders",
        "focus": "Market-cycle logistics, dispute mediation, archival stewardship, and cross-town provenance.",
        "regional_note": "Align Eke/Orie/Afo/Nkwo schedules with local market charters and transport corridors.",
        "by_phase": {
            "new-moon": "Draft: Close ledger cycles, reconcile credit/inventory, and schedule quiet council prep.",
            "waxing-crescent": "Draft: Confirm supplier dispatches and verify town-specific market exemptions.",
            "first-quarter": "Draft: Hold mediation sittings and clear pending guild/association correspondence.",
            "waxing-gibbous": "Draft: Stage bulk goods for peak market days; verify weights, measures, and receipts.",
            "full-moon": "Draft: Convene public assemblies, cultural briefings, and inter-village announcements.",
            "waning-gibbous": "Draft: Settle accounts, audit transport costs, and document oral testimonies.",
            "last-quarter": "Draft: Review upcoming festival/calendar transitions and update archive indexes.",
            "waning-crescent": "Draft: Preserve fragile manuscripts/audio and tag unconfirmed attributions (verification pending).",
        },
    },
}

MOON_PHASE_LIST = [
    {"slug": slug, **data}
    for slug, data in MOON_PHASES.items()
]