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

MOON_PHASE_LIST = [
    {"slug": slug, **data}
    for slug, data in MOON_PHASES.items()
]