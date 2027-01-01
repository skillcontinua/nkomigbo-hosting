# C:\hosting\nkomigbo_hosting\subjects\views.py
import json
import urllib.request
from pathlib import Path
from django.conf import settings
from django.contrib.staticfiles import finders
from django.http import Http404, JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.views.generic import TemplateView
from .four_day_week_monographs import FOUR_DAY_MONOGRAPHS
from .models import Subject, Page, MonographOrder
from .sacred_objects_registry import SACRED_OBJECT_SPECS, resolve_sacred_object
from subjects.alias_routing import redirect_subject_alias_if_needed

from .moon_phases_odinala import (
    MOON_PHASE_LIST,
    MOON_PHASES,
    MOON_PHASES_OVERVIEW,
    MOON_SIGNIFICANCE,
    MOON_VOCATIONS,
)

LNG_DATA_ROOT = Path(settings.BASE_DIR) / "subjects" / "data" / "lng"

LNG_PAGE_MANIFESTS = {
    "igbo-alphabet-and-orthography-foundations": [("words", "alphabet_orthography")],
    "igbo-vowels-and-vowel-classes": [("words", "vowel_classes")],
    "igbo-consonants-types-and-groupings": [("words", "consonant_inventory")],
    "igbo-vowel-harmony-nkwekorita-udaume": [("words", "vowel_word_forms")],
    "tonal-grammar-and-semantic-precision": [("words", "grammar_forms")],
    "onu-ogugu-igbo-counting-and-vigecimal-mathematics": [
        ("numbers", "vigesimal_base20_counting"),
        ("numbers", "decimal_base10_counting"),
    ],
}

COUNTING_SYSTEM_ALIASES = {
    "ogu_och": ("ogu_och", "vigesimal_base20_counting"),
    "vigesimal_base20_counting": ("ogu_och", "vigesimal_base20_counting"),
    "ogu_ohr": ("ogu_ohr", "decimal_base10_counting"),
    "decimal_base10_counting": ("ogu_ohr", "decimal_base10_counting"),
}


def load_lng_manifest(bucket: str, topic_key: str) -> dict | None:
    if bucket not in {"words", "numbers"}:
        return None
    safe_key = Path(topic_key).name
    path = LNG_DATA_ROOT / bucket / f"{safe_key}.json"
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def load_lng_manifests(page_slug: str) -> list[dict]:
    refs = LNG_PAGE_MANIFESTS.get(page_slug) or []
    loaded = []
    for bucket, topic_key in refs:
        manifest = load_lng_manifest(bucket, topic_key)
        if manifest is not None:
            loaded.append(manifest)
    return loaded


def get_renderable_media(enrichment: dict) -> list[dict]:
    items = []
    for entry in (enrichment or {}).get("media") or []:
        static_path = (entry.get("static_path") or "").lstrip("/")
        if not static_path:
            continue
        if finders.find(static_path):
            items.append({**entry, "static_path": static_path})
    return items


def sacred_objects_hub(request):
    return render(
        request,
        "subjects/odinala/sacred_objects/index.html",
        {
            "sacred_objects": SACRED_OBJECT_SPECS,
            "overview": {"title": "Sacred Objects — Ọdịnala Monographs"},
        },
    )


def sacred_object_detail(request, slug: str):
    spec = resolve_sacred_object(slug)
    if spec is None:
        raise Http404(f"Unknown sacred object: {slug}")
    context = {
        "sacred_object": spec,
        "sacred_objects": SACRED_OBJECT_SPECS,
        "overview": {"title": spec.title},
    }
    return render(request, spec.template_name, context)


class FourDayWeekOverviewView(TemplateView):
    template_name = "subjects/odinala/four_day_week/four_day_week_overview.html"


class FourDayElementOverviewView(TemplateView):
    day_slug: str = ""

    def get_template_names(self):
        day = (self.day_slug or self.kwargs.get("day") or "").lower()
        if day not in FOUR_DAY_MONOGRAPHS:
            raise Http404(f"Unknown four-day element: {day}")
        return [f"subjects/odinala/four_day_week/{day}/{day}_overview.html"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        day = (self.day_slug or self.kwargs.get("day") or "").lower()
        monograph = FOUR_DAY_MONOGRAPHS.get(day)
        if not monograph:
            raise Http404(f"Unknown four-day element: {day}")
        enrichment = monograph.get("enrichment") or {}
        context.update({
            "day": day,
            "monograph": monograph,
            "enrichment": enrichment,
            "renderable_media": get_renderable_media(enrichment),
        })
        return context


THEMATIC_DOMAINS = [
    {
        'key': 'heritage',
        'title': 'I. Heritage, Society & People',
        'subtitle': 'Foundational history, institutions, cultural life, and key figures across centuries',
        'items': [
            {'slugs': ('history',), 'names': ('History',), 'icon': '🏛️'},
            {'slugs': ('slavery',), 'names': ('Slavery',), 'icon': '⛓️'},
            {'slugs': ('culture',), 'names': ('Culture',), 'icon': '🎭'},
            {'slugs': ('people',), 'names': ('People',), 'icon': '👥'},
            {'slugs': ('tradition',), 'names': ('Tradition',), 'icon': '🪘'},
            {'slugs': ('persons',), 'names': ('Persons',), 'icon': '📜'},
            {'slugs': ('struggles',), 'names': ('Struggles',), 'icon': '🛡️'},
        ],
    },
    {
        'key': 'language',
        'title': 'II. Language & Orthography',
        'subtitle': 'The 43-letter thesis, indigenous scripts, counting systems, and living Igbo usage',
        'items': [
            {'slugs': ('language1', 'language-evolution', 'language_evolution'), 'names': ('Language Evolution',), 'icon': '✍️'},
            {'slugs': ('lang2', 'contemporary-igbo', 'contemporary_igbo', 'contemporaryigbo'), 'names': ('Contemporary Igbo',), 'icon': '🗣️'},
        ],
    },
    {
        'key': 'cosmology',
        'title': 'III. Cosmology, Faith & Odinala',
        'subtitle': 'Philosophy of belief, world religions, esoteric traditions, Christianity, Islam, and Odinala',
        'items': [
            {'slugs': ('belief',), 'names': ('Belief',), 'icon': '✨'},
            {'slugs': ('religion',), 'names': ('Religion',), 'icon': '🕯️'},
            {'slugs': ('esoterism',), 'names': ('Esoterism',), 'icon': '🔮'},
            {'slugs': ('christianity',), 'names': ('Christianity',), 'icon': '✝️'},
            {'slugs': ('islam',), 'names': ('Islam',), 'icon': '☪️'},
            {'slugs': ('odinala',), 'names': ('Odinala',), 'icon': '🌿'},
        ],
    },
    {
        'key': 'sovereignty',
        'title': 'IV. Sovereignty, Conflict & Geopolitics',
        'subtitle': 'Modern political history, resistance movements, Biafra, Nigeria, and Pan-African context',
        'items': [
            {'slugs': ('pogrom',), 'names': ('Pogrom',), 'icon': '🕯️'},
            {'slugs': ('resistance',), 'names': ('Resistance',), 'icon': '✊'},
            {'slugs': ('biafra',), 'names': ('Biafra',), 'icon': '🌅'},
            {'slugs': ('nigeria',), 'names': ('Nigeria',), 'icon': '🗺️'},
            {'slugs': ('africa',), 'names': ('Africa',), 'icon': '🌍'},
        ],
    },
    {
        'key': 'diaspora',
        'title': 'V. Global Diaspora & Platform',
        'subtitle': 'Igbo and African presence abroad, historical encounters, and the Nkomigbo mission',
        'items': [
            {'slugs': ('uk',), 'names': ('UK',), 'icon': '🇬🇧'},
            {'slugs': ('europe',), 'names': ('Europe',), 'icon': '🇪🇺'},
            {'slugs': ('arabs',), 'names': ('Arabs',), 'icon': '🧭'},
            {'slugs': ('about',), 'names': ('About',), 'icon': '📖'},
        ],
    },
]


def subject_list(request):
    all_subjects = list(Subject.objects.prefetch_related('pages').order_by('order', 'name'))

    by_slug = {s.slug.lower(): s for s in all_subjects}
    by_name = {s.name.strip().lower(): s for s in all_subjects}
    placed_ids = set()
    domain_groups = []

    for domain in THEMATIC_DOMAINS:
        matched_subjects = []
        for item in domain['items']:
            subj = None
            for slug in item['slugs']:
                if slug in by_slug and by_slug[slug].id not in placed_ids:
                    subj = by_slug[slug]
                    break
            if not subj:
                for name in item['names']:
                    if name.lower() in by_name and by_name[name.lower()].id not in placed_ids:
                        subj = by_name[name.lower()]
                        break
            if subj:
                subj.display_icon = item['icon']
                subj.published_page_count = sum(1 for p in subj.pages.all() if p.is_published)
                matched_subjects.append(subj)
                placed_ids.add(subj.id)

        if matched_subjects:
            domain_groups.append({
                'key': domain['key'],
                'title': domain['title'],
                'subtitle': domain['subtitle'],
                'subjects': matched_subjects,
                'count': len(matched_subjects),
            })

    # Safety net: show any subject not mapped in THEMATIC_DOMAINS above
    leftover = [s for s in all_subjects if s.id not in placed_ids]
    if leftover:
        for s in leftover:
            s.display_icon = '📚'
            s.published_page_count = sum(1 for p in s.pages.all() if p.is_published)
        domain_groups.append({
            'key': 'other',
            'title': 'VI. Additional Subjects',
            'subtitle': 'Newly added reference sections',
            'subjects': leftover,
            'count': len(leftover),
        })

    total_pages = Page.objects.filter(is_published=True).count()
    return render(request, 'subjects/subject_list.html', {
        'subjects': all_subjects,
        'domain_groups': domain_groups,
        'total_pages': total_pages,
        'total_subjects': len(all_subjects),
    })


def subject_detail(request, subject_slug):
    alias_resp = redirect_subject_alias_if_needed(request, subject_slug)
    if alias_resp is not None:
        return alias_resp

    subject = get_object_or_404(Subject, slug=subject_slug)
    pages = list(subject.pages.filter(is_published=True).order_by('order'))

    page_tracks = {}
    if subject.slug == 'lang2':
        from subjects.management.commands.seed_data.domain2_language import get_lang2_track_map
        page_tracks = get_lang2_track_map()
        for page in pages:
            meta = page_tracks.get(page.slug)
            if meta:
                page.track_key = meta['key']
                page.track_label = meta['label']
            else:
                page.track_key = 'reference'
                page.track_label = 'Reference'

    person_entries = []
    if subject.slug == 'persons':
        from subjects.persons_registry import load_persons_registry
        person_entries = load_persons_registry()
    return render(request, 'subjects/subject_detail.html', {
        'subject': subject,
        'pages': pages,
        'page_tracks': page_tracks,
        'person_entries': person_entries,
        'registry_available': bool(person_entries),
    })


def page_detail(request, subject_slug, page_slug):
    subject = get_object_or_404(Subject, slug=subject_slug)
    page = get_object_or_404(Page, slug=page_slug, subject=subject)
    pages = list(subject.pages.filter(is_published=True).order_by('order'))
    idx = pages.index(page) if page in pages else -1
    next_page = pages[idx + 1] if 0 <= idx < len(pages) - 1 else None
    prev_page = pages[idx - 1] if idx > 0 else None

    lng_manifests = load_lng_manifests(page.slug)
    lng_selected_system = ""
    if page.slug == "onu-ogugu-igbo-counting-and-vigecimal-mathematics":
        raw_system = (request.GET.get("system") or "").strip().lower()
        resolved = COUNTING_SYSTEM_ALIASES.get(raw_system)
        if resolved:
            lng_selected_system, selected_key = resolved
            lng_manifests = [m for m in lng_manifests if m.get("topic_key") == selected_key]

    return render(request, 'subjects/page_detail.html', {
        'subject': subject,
        'page': page,
        'next_page': next_page,
        'prev_page': prev_page,
        'lng_manifests': lng_manifests,
        'lng_manifest': lng_manifests[0] if lng_manifests else None,
        'lng_selected_system': lng_selected_system,
    })


def monograph_store_view(request):
    subjects = list(Subject.objects.filter(is_public=True).order_by('order', 'name'))
    selected_slug = (request.GET.get('subject') or request.POST.get('subject_slug') or 'all-compendium').strip()
    order_obj = None
    error = None
    form_data = {'full_name': '', 'email': '', 'subject_slug': selected_slug}

    if request.method == 'POST':
        full_name = (request.POST.get('full_name') or '').strip()
        email = (request.POST.get('email') or '').strip()
        subject_slug = (request.POST.get('subject_slug') or 'all-compendium').strip()
        form_data = {'full_name': full_name, 'email': email, 'subject_slug': subject_slug}

        if not full_name or not email:
            error = "Please enter both your full name and email address."
        else:
            if subject_slug == 'all-compendium':
                edition_title = f"Complete 43-Letter Orthography Proof & {len(subjects)}-Subject Compendium"
                amount_ngn = 5000
            else:
                subj = get_object_or_404(Subject, slug=subject_slug, is_public=True)
                edition_title = f"Nkomigbo Monograph: {subj.name} ({subj.page_count} Chapters)"
                amount_ngn = 1500

            order_obj = MonographOrder.objects.create(
                subject_slug=subject_slug,
                edition_title=edition_title,
                full_name=full_name,
                email=email,
                amount_ngn=amount_ngn,
                is_paid=False,
            )

    lookup_id = (request.GET.get('order_id') or '').strip().upper()
    if lookup_id:
        found = MonographOrder.objects.filter(order_id=lookup_id, is_paid=True).first()
        if found:
            return redirect('subjects:monograph_reader', order_id=found.order_id)
        error = f"No verified paid monograph order found for '{lookup_id}'."

    paystack_pk = getattr(settings, 'PAYSTACK_PUBLIC_KEY', '')
    return render(request, 'subjects/monograph_store.html', {
        'subjects': subjects,
        'selected_slug': selected_slug,
        'order_obj': order_obj,
        'error': error,
        'form_data': form_data,
        'paystack_public_key': paystack_pk,
    })


@require_POST
def monograph_verify_payment_view(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
    except Exception:
        payload = request.POST

    reference = (payload.get('reference') or '').strip()
    if not reference:
        return JsonResponse({'ok': False, 'error': 'Missing payment reference.'}, status=400)

    order = get_object_or_404(MonographOrder, paystack_reference=reference)
    secret_key = getattr(settings, 'PAYSTACK_SECRET_KEY', '')

    if secret_key:
        req = urllib.request.Request(
            f"https://api.paystack.co/transaction/verify/{reference}",
            headers={"Authorization": f"Bearer {secret_key}", "User-Agent": "Nkomigbo/1.0"},
        )
        try:
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode('utf-8'))
            if data.get('status') and data.get('data', {}).get('status') == 'success':
                from core.payments import fulfill_paystack_reference
                fulfill_paystack_reference(reference)
                return JsonResponse({'ok': True, 'redirect_url': f"/subjects/monographs/{order.order_id}/"})
            return JsonResponse({'ok': False, 'error': 'Paystack payment not confirmed.'}, status=400)
        except Exception as exc:
            return JsonResponse({'ok': False, 'error': f'Verification error: {exc}'}, status=502)
    else:
        from core.payments import fulfill_paystack_reference
        fulfill_paystack_reference(reference)
        return JsonResponse({'ok': True, 'redirect_url': f"/subjects/monographs/{order.order_id}/"})


def monograph_reader_view(request, order_id):
    order = get_object_or_404(MonographOrder, order_id=order_id.upper(), is_paid=True)
    if order.subject_slug == 'all-compendium':
        sections = []
        for s in Subject.objects.filter(is_public=True).order_by('order', 'name'):
            pages = list(Page.objects.filter(subject=s, is_published=True).order_by('order', 'id'))
            if pages:
                sections.append({'subject': s, 'pages': pages})
    else:
        subj = get_object_or_404(Subject, slug=order.subject_slug)
        pages = list(Page.objects.filter(subject=subj, is_published=True).order_by('order', 'id'))
        sections = [{'subject': subj, 'pages': pages}]

    return render(request, 'subjects/monograph_reader.html', {
        'order': order,
        'sections': sections,
    })


def four_day_monograph_detail(request, day, topic):
    day_data = FOUR_DAY_MONOGRAPHS.get(day)
    if not day_data:
        raise Http404("Unknown four-day week day.")

    section = day_data["sections"].get(topic)
    if not section:
        raise Http404("Unknown monograph topic.")

    enrichment = day_data.get("enrichment") or {}
    context = {
        "day": day,
        "topic": topic,
        "day_data": day_data,
        "section": section,
        "enrichment": enrichment,
        "renderable_media": get_renderable_media(enrichment),
        "topic_nav": [
            (slug, meta["title"], meta["status"])
            for slug, meta in day_data["sections"].items()
        ],
    }
    return render(
        request,
        "subjects/odinala/four_day_week/monograph_detail.html",
        context,
    )


def moon_phases_overview(request):
    selected_slug = (request.GET.get("phase") or "").strip().lower()
    selected_phase = MOON_PHASES.get(selected_slug) if selected_slug else None

    phases_list = [
        {"slug": slug, **meta}
        for slug, meta in MOON_PHASES.items()
    ]

    context = {
        "overview": MOON_PHASES_OVERVIEW,
        "phases": phases_list,
        "selected_slug": selected_slug if selected_phase else "",
        "selected_phase": selected_phase,
    }

    return render(
        request,
        "subjects/odinala/moon_phases/overview.html",
        context,
    )


def moon_phases_significance(request):
    return render(
        request,
        'subjects/odinala/moon_phases/significance.html',
        {
            'overview': MOON_PHASES_OVERVIEW,
            'phases': MOON_PHASES,
            'phase_list': MOON_PHASE_LIST,
            'significance': MOON_SIGNIFICANCE,
        },
    )


def moon_phases_vocations(request):
    vocation_sections = []
    for key, spec in MOON_VOCATIONS.items():
        rows = [
            {
                'phase': phase,
                'guidance': spec['by_phase'].get(phase['slug'], ''),
            }
            for phase in MOON_PHASE_LIST
        ]
        vocation_sections.append({
            'key': key,
            'label': spec['label'],
            'focus': spec['focus'],
            'rows': rows,
        })

    return render(
        request,
        'subjects/odinala/moon_phases/vocations.html',
        {
            'overview': MOON_PHASES_OVERVIEW,
            'vocations': MOON_VOCATIONS,
            'vocation_sections': vocation_sections,
        },
    )