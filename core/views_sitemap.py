from django.http import HttpResponse
from subjects.models import Subject, Page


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

    urls = [
        f"  <url><loc>{base}{path}</loc><changefreq>{freq}</changefreq><priority>{prio}</priority></url>"
        for path, prio, freq in static_paths
    ]

    for slug in Subject.objects.filter(is_public=True).order_by("order").values_list("slug", flat=True):
        urls.append(
            f"  <url><loc>{base}/subjects/{slug}/</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>"
        )

    for subj_slug, page_slug in (
        Page.objects.filter(is_published=True, subject__is_public=True)
        .values_list("subject__slug", "slug")
    ):
        urls.append(
            f"  <url><loc>{base}/subjects/{subj_slug}/{page_slug}/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>"
        )

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>"
    )
    return HttpResponse(xml, content_type="application/xml")


def robots_txt(request):
    base = f"{request.scheme}://{request.get_host()}"
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin/\n"
        "Disallow: /payments/\n"
        f"Sitemap: {base}/sitemap.xml\n"
    )
    return HttpResponse(content, content_type="text/plain")
