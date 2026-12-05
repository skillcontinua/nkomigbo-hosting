from django.shortcuts import render, redirect
from django.contrib import messages
from .models import SiteObservation

SUBJECTS_22 = [
    # Group 1: Heritage, Society & People
    {"slug": "history", "name": "History", "pages": 6, "desc": "Timelines, migrations, kingdoms"},
    {"slug": "slavery", "name": "Slavery", "pages": 5, "desc": "Atlantic trade, osu"},
    {"slug": "culture", "name": "Culture", "pages": 5, "desc": "Arts, customs, festivals"},
    {"slug": "people", "name": "People", "pages": 5, "desc": "Equiano to Adichie"},
    {"slug": "tradition", "name": "Tradition", "pages": 5, "desc": "Igbo institutions"},
    {"slug": "persons", "name": "Persons", "pages": 5, "desc": "Biographical"},
    {"slug": "struggles", "name": "Struggles", "pages": 5, "desc": "Five centuries"},
    # Group 2: Language & Scripts
    {"slug": "language1", "name": "Language Evolution", "pages": 5, "desc": "Evolution, scripts, 43-letter orthography, counting"},
    {"slug": "lang2", "name": "Contemporary Igbo", "pages": 5, "desc": "Present-day grammar, speech, modern usage"},
    # Group 3: Cosmology, Faith & Spirituality
    {"slug": "belief", "name": "Belief", "pages": 5, "desc": "Chukwu, Chi, cosmology, worldview"},
    {"slug": "religion", "name": "Religion", "pages": 15, "desc": "Thesis level"},
    {"slug": "esoterism", "name": "Esoterism", "pages": 7, "desc": "Western, Eastern, African"},
    {"slug": "odinala", "name": "Odinala", "pages": 7, "desc": "EKE ORIE AFO NKWO - 4 Elements, Deities, Shrines, Cults"},
    # Group 4: Sovereignty, Conflict & Geopolitics
    {"slug": "pogrom", "name": "Pogrom", "pages": 5, "desc": "1966 massacres"},
    {"slug": "resistance", "name": "Resistance", "pages": 5, "desc": "IPOB"},
    {"slug": "biafra", "name": "Biafra", "pages": 5, "desc": "War, causes, famine"},
    {"slug": "nigeria", "name": "Nigeria", "pages": 5, "desc": "Politics, oil"},
    {"slug": "africa", "name": "Africa", "pages": 5, "desc": "Pre-colonial"},
    # Group 5: Diaspora & Platform
    {"slug": "uk", "name": "UK", "pages": 5, "desc": "Diaspora in Britain"},
    {"slug": "europe", "name": "Europe", "pages": 5, "desc": "African diaspora"},
    {"slug": "arabs", "name": "Arabs", "pages": 5, "desc": "Arab-African"},
    {"slug": "about", "name": "About", "pages": 5, "desc": "What Nkomigbo is"},
]

def home(request):
    return render(request, 'core/home.html', {'subjects': SUBJECTS_22})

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

def landing(request):
    return render(request, 'core/landing.html', {'subjects': SUBJECTS_22})
