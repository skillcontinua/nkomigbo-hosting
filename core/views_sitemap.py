# C:\hosting\nkomigbo_hosting\core\views_sitemap.py
from xml.sax.saxutils import escape
from django.http import HttpResponse
from subjects.four_day_week_monographs import FOUR_DAY_MONOGRAPHS
from subjects.models import Page, Subject


def _url_entry(loc: str, changefreq: str, priority: str) -> str:
    safe_loc = escape(loc.strip())
    return (
        f"  <url><loc>{safe_loc}</loc>"
        f"<changefreq>{changefreq}</changefreq>"
        f"<priority>{priority}</priority></url>"
    )


def custom_sitemap(request):
    base = f"{request.scheme}://{request.get_host()}"
    static_paths = [
        ("/", "1.0", "daily"),
        ("/home/", "0.9", "daily"),
        ("/subjects/", "0.9", "weekly"),
        ("/subjects/monographs/", "0.8", "weekly"),
        ("/amuzhi/", "0.9", "daily"),
        ("/amuzhi/certificate/", "0.9", "weekly"),
        ("/amuzhi/today/", "0.8", "daily"),
        ("/amuzhi/calculator/", "0.8", "weekly"),
        ("/subjects/odinala/moon-phases/", "0.8", "weekly"),
        ("/subjects/odinala/moon-phases/significance/", "0.7", "monthly"),
        ("/subjects/odinala/moon-phases/vocations/", "0.7", "monthly"),
        ("/amuzhi/festival/", "0.8", "monthly"),
        ("/awag/", "0.8", "weekly"),
        ("/community/", "0.7", "daily"),
    ]

    urls = []
    seen = set()

    def add_loc(path: str, freq: str, prio: str) -> None:
        cleaned = (path or "").strip()
        if not cleaned:
            return
        if not cleaned.startswith("/"):
            cleaned = "/" + cleaned
        loc = f"{base}{cleaned}"
        if loc in seen:
            return
        seen.add(loc)
        urls.append(_url_entry(loc, freq, prio))

    for path, prio, freq in static_paths:
        add_loc(path, freq, prio)

    for day, day_data in FOUR_DAY_MONOGRAPHS.items():
        day_slug = (day or "").strip()
        if not day_slug:
            continue
        for topic in (day_data.get("sections") or {}).keys():
            topic_slug = (topic or "").strip()
            if topic_slug:
                add_loc(
                    f"/subjects/odinala/four-day-week/{day_slug}/{topic_slug}/",
                    "monthly",
                    "0.6",
                )

    for slug in (
        Subject.objects.filter(is_public=True)
        .exclude(slug__isnull=True)
        .exclude(slug="")
        .order_by("order")
        .values_list("slug", flat=True)
    ):
        add_loc(f"/subjects/{slug}/", "weekly", "0.8")

    for subj_slug, page_slug in (
        Page.objects.filter(is_published=True, subject__is_public=True)
        .exclude(slug__isnull=True)
        .exclude(slug="")
        .values_list("subject__slug", "slug")
    ):
        if subj_slug and page_slug:
            add_loc(f"/subjects/{subj_slug}/{page_slug}/", "monthly", "0.7")

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>"
    )
    return HttpResponse(xml, content_type="application/xml; charset=utf-8")


def robots_txt(request):
    base = f"{request.scheme}://{request.get_host()}"
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin/\n"
        "Disallow: /payments/\n"
        f"Sitemap: {base}/sitemap.xml\n"
    )
    return HttpResponse(content, content_type="text/plain; charset=utf-8")