from django.http import HttpResponse
from subjects.models import Subject, Page


def custom_sitemap(request):
    base = "https://nkomigbo-hosting.onrender.com"
    static_paths = [
        ("/", "1.0", "daily"),
        ("/home/", "0.9", "daily"),
        ("/subjects/", "0.9", "weekly"),
        ("/subjects/monographs/", "0.8", "weekly"),
        ("/amuzhi/", "0.9", "daily"),
        ("/amuzhi/certificate/", "0.9", "weekly"),
        ("/amuzhi/today/", "0.8", "daily"),
        ("/amuzhi/calculator/", "0.8", "weekly"),
        ("/amuzhi/festival/", "0.8", "monthly"),
        ("/awag/", "0.8", "weekly"),
        ("/community/", "0.7", "daily"),
    ]

    urls = []
    for path, prio, freq in static_paths:
        urls.append(
            f"  <url><loc>{base}{path}</loc><changefreq>{freq}</changefreq><priority>{prio}</priority></url>"
        )

    for subj in Subject.objects.filter(is_public=True).order_by("order"):
        urls.append(
            f"  <url><loc>{base}/subjects/{subj.slug}/</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>"
        )

    for page in Page.objects.filter(is_published=True, subject__is_public=True).select_related("subject"):
        urls.append(
            f"  <url><loc>{base}/subjects/{page.subject.slug}/{page.slug}/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>"
        )

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>"
    )
    return HttpResponse(xml, content_type="application/xml")


def robots_txt(request):
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin/\n"
        "Disallow: /payments/\n"
        "Sitemap: https://nkomigbo-hosting.onrender.com/sitemap.xml\n"
    )
    return HttpResponse(content, content_type="text/plain")
