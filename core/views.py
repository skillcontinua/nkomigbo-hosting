# C:\hosting\nkomigbo_hosting\core\views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import SiteObservation

SUBJECT_GROUPS = [
    {
        "title": "I. Heritage, Society & People",
        "subtitle": "Foundational history, institutions, cultural life, and key figures across centuries",
        "accent": "#0a4a3a",
        "badge_bg": "#e8f5e9",
        "subjects": [
            {"slug": "history", "name": "History", "icon": "🏛️", "pages": 6, "desc": "Timelines, migrations, and ancient kingdoms"},
            {"slug": "slavery", "name": "Slavery", "icon": "⛓️", "pages": 5, "desc": "Transatlantic trade, Aro networks, and Osu"},
            {"slug": "culture", "name": "Culture", "icon": "🎭", "pages": 5, "desc": "Arts, masquerades, customs, and festivals"},
            {"slug": "people", "name": "People", "icon": "👥", "pages": 5, "desc": "Collective identity from Equiano to Adichie"},
            {"slug": "tradition", "name": "Tradition", "icon": "🪘", "pages": 5, "desc": "Ozo titles, age grades, and village governance"},
            {"slug": "persons", "name": "Persons", "icon": "📜", "pages": 5, "desc": "Biographical profiles of pioneers and thinkers"},
            {"slug": "struggles", "name": "Struggles", "icon": "🛡️", "pages": 5, "desc": "Five centuries of resilience and self-determination"},
        ],
    },
    {
        "title": "II. Language & Orthography",
        "subtitle": "The 43-letter thesis, indigenous scripts, counting systems, and living Igbo usage",
        "accent": "#8c6200",
        "badge_bg": "#fff8e1",
        "subjects": [
            {"slug": "language1", "name": "Language Evolution", "icon": "✍️", "pages": 5, "desc": "Scripts (Nsibidi, Ndebe), 43-letter law, and counting"},
            {"slug": "lang2", "name": "Contemporary Igbo", "icon": "🗣️", "pages": 5, "desc": "Present-day grammar, speech, and modern usage"},
        ],
    },
    {
        "title": "III. Cosmology, Faith & Odinala",
        "subtitle": "Sacred worldview, comparative religion, esoteric traditions, and the four elements",
        "accent": "#5b2c6f",
        "badge_bg": "#f5eef8",
        "subjects": [
            {"slug": "belief", "name": "Belief", "icon": "✨", "pages": 5, "desc": "Chukwu, personal Chi, destiny, and worldview"},
            {"slug": "religion", "name": "Religion", "icon": "🕯️", "pages": 15, "desc": "Thesis-level comparative theology and sacred texts"},
            {"slug": "esoterism", "name": "Esoterism", "icon": "🔮", "pages": 7, "desc": "Western, Eastern, and African mystical traditions"},
            {"slug": "odinala", "name": "Odinala", "icon": "🌿", "pages": 7, "desc": "Eke (Fire), Orie (Water), Afo (Earth), Nkwo (Air)"},
        ],
    },
    {
        "title": "IV. Sovereignty, Conflict & Geopolitics",
        "subtitle": "Modern political history, resistance movements, Biafra, Nigeria, and Pan-African context",
        "accent": "#922b21",
        "badge_bg": "#fdedec",
        "subjects": [
            {"slug": "pogrom", "name": "Pogrom", "icon": "🕯️", "pages": 5, "desc": "1966 massacres and forced displacement"},
            {"slug": "resistance", "name": "Resistance", "icon": "✊", "pages": 5, "desc": "Self-determination movements and civic advocacy"},
            {"slug": "biafra", "name": "Biafra", "icon": "🌅", "pages": 5, "desc": "1967–1970 war, blockade, and survival"},
            {"slug": "nigeria", "name": "Nigeria", "icon": "🗺️", "pages": 5, "desc": "Federal politics, economy, and structural questions"},
            {"slug": "africa", "name": "Africa", "icon": "🌍", "pages": 5, "desc": "Pre-colonial civilizations and continental links"},
        ],
    },
    {
        "title": "V. Global Diaspora & Platform",
        "subtitle": "Igbo and African presence abroad, historical encounters, and the Nkomigbo mission",
        "accent": "#1b4f72",
        "badge_bg": "#ebf5fb",
        "subjects": [
            {"slug": "uk", "name": "UK", "icon": "🇬🇧", "pages": 5, "desc": "Igbo heritage, scholarship, and diaspora in Britain"},
            {"slug": "europe", "name": "Europe", "icon": "🇪🇺", "pages": 5, "desc": "Continental diaspora communities and archives"},
            {"slug": "arabs", "name": "Arabs", "icon": "🧭", "pages": 5, "desc": "Trans-Saharan trade and Arab-African encounters"},
            {"slug": "about", "name": "About", "icon": "📖", "pages": 5, "desc": "What Nkomigbo is, methodology, and open invitation"},
        ],
    },
]

SUBJECTS_22 = [subj for grp in SUBJECT_GROUPS for subj in grp["subjects"]]

def _hydrate_groups():
    try:
        from subjects.models import Subject
        counts = dict(Subject.objects.filter(is_public=True).values_list('slug', 'page_count'))
    except Exception:
        counts = {}
    hydrated = []
    for grp in SUBJECT_GROUPS:
        g_copy = dict(grp)
        s_list = []
        for s in grp["subjects"]:
            s_copy = dict(s)
            if counts.get(s["slug"]):
                s_copy["pages"] = counts[s["slug"]]
            s_list.append(s_copy)
        g_copy["subjects"] = s_list
        hydrated.append(g_copy)
    return hydrated

def home(request):
    groups = _hydrate_groups()
    flat = [s for g in groups for s in g["subjects"]]
    return render(request, 'core/home.html', {'subjects': flat, 'subject_groups': groups})

def add_observation(request):
    if request.method == 'POST':
        SiteObservation.objects.create(
            page_url=request.POST.get('page', '')[:500],
            observation=request.POST.get('text', ''),
            visitor_name=request.POST.get('name', '')[:100],
            contact_email=request.POST.get('email', '')[:100],
        )
        messages.success(request, "Daalu! Nkomigbo observation received.")
    return redirect(request.POST.get('page', '/') or '/')

def home(request):
    groups = _hydrate_groups()
    flat = [s for g in groups for s in g["subjects"]]
    total_pages = sum(s["pages"] for s in flat)
    return render(request, 'core/home.html', {
        'subjects': flat,
        'subject_groups': groups,
        'total_subjects': len(flat),
        'total_pages': total_pages,
    })

def landing(request):
    groups = _hydrate_groups()
    flat = [s for g in groups for s in g['subjects']]
    total_pages = sum(s["pages"] for s in flat)
    return render(request, 'core/landing.html', {
        'subjects': flat,
        'subject_groups': groups,
        'total_subjects': len(flat),
        'total_pages': total_pages,
    })
