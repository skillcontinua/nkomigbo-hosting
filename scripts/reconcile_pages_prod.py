import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
import django  # noqa: E402
django.setup()

from django.db import transaction  # noqa: E402
from django.db.models import Q  # noqa: E402
from subjects.models import Page, Subject  # noqa: E402

REASSIGNMENTS = {
    "persons":   [(133, 5)],
    "odinala":   [(120, 9)],
    "religion":  [(220, 11), (221, 12), (222, 13), (223, 14)],
    "tradition": [(228, 8)],
    "belief":    [(209, 5)],
    "esoterism": [(225, 7), (226, 8)],
    "pogrom":    [(135, 5)],
}

REMAP = {
    "/static/images/subjects/odinala/eke-deity-amadioha-lightning.jpg": "/static/subjects/gods/amadi1.jpg",
    "/static/images/subjects/odinala/eke-symbol-sacred-python.jpg": "/static/subjects/gods/python_royal.jpg",
    "/static/images/subjects/odinala/eke-deity-ikenga.jpg": "/static/subjects/ikenga/ik_0.jpg",
    "/static/images/subjects/odinala/oji-3-lobes-ikenga.jpg": "/static/subjects/ikenga/ik_1.jpg",
    "/static/images/subjects/odinala/eke-deity-agwu-nsi.jpg": "/static/subjects/ikenga/ik_2.jpg",
    "/static/images/subjects/odinala/eke-deity-nne-agwu.jpg": "/static/subjects/ikenga/ik_3.jpg",
    "/static/images/subjects/odinala/eke-deity-anyinu-sun.jpg": "/static/subjects/gods/amadi2.jpg",
    "/static/images/subjects/odinala/eke-forge-hearth-altar.jpg": "/static/subjects/gods/ekwensu2.jpg",
    "/static/images/subjects/odinala/market-day-eke-fire.jpg": "/static/subjects/gods/amadi1.jpg",
    "/static/images/subjects/odinala/market-day-orie-water.jpg": "/static/subjects/gods/royal_python.jpg",
    "/static/images/subjects/odinala/market-day-afo-earth.jpg": "/static/subjects/ikenga/ik_6.jpg",
    "/static/images/subjects/odinala/market-day-nkwo-air.jpg": "/static/subjects/gods/python_royal4.jpg",
    "/static/images/subjects/odinala/cola-acuminata-vs-cola-nitida.jpg": "/static/subjects/ikenga/ik_7.jpg",
    "/static/images/subjects/odinala/oji-1-lobe-mmuo.jpg": "/static/subjects/gods/ekwensu.png",
    "/static/images/subjects/odinala/oji-2-lobes-gworo.jpg": "/static/subjects/ikenga/ik_8.jpg",
    "/static/images/subjects/odinala/oji-4-lobes-udo-na-ngozi.jpg": "/static/subjects/ikenga/ik_9.jfif",
    "/static/images/subjects/odinala/oji-5-lobes-omumu.jpg": "/static/subjects/ikenga/ik_10.jpg",
    "/static/images/subjects/odinala/oji-6-lobes-ndi-ichie.jpg": "/static/subjects/ikenga/ik_0.jpg",
    "/static/images/subjects/odinala/oji-7-lobes-asaa.jpg": "/static/subjects/ikenga/ik_1.jpg",
    "/static/images/subjects/odinala/oji-8-lobes-asato.jpg": "/static/subjects/ikenga/ik_2.jpg",
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="Write changes to target DB")
    args = parser.parse_args()

    order_changes = 0
    url_changes = 0

    with transaction.atomic():
        for s_slug, pairs in REASSIGNMENTS.items():
            subj = Subject.objects.filter(slug=s_slug).first()
            if not subj:
                continue
            for page_id, target_order in pairs:
                p = Page.objects.filter(id=page_id, subject=subj).first()
                if p and p.order != target_order:
                    print(f"[ORDER] {s_slug} id={p.id} {p.order} -> {target_order}")
                    order_changes += 1
                    if args.apply:
                        p.order = target_order
                        p.save(update_fields=["order"])

        qs = Page.objects.filter(
            Q(content__contains="/static/images/subjects/odinala/")
            | Q(content_enhanced__contains="/static/images/subjects/odinala/")
        )
        for p in qs:
            c = p.content or ""
            ce = p.content_enhanced or ""
            for src, dst in REMAP.items():
                c = c.replace(src, dst)
                ce = ce.replace(src, dst)
            fields = []
            if c != (p.content or ""):
                p.content = c
                fields.append("content")
            if ce != (p.content_enhanced or ""):
                p.content_enhanced = ce
                fields.append("content_enhanced")
            if fields:
                print(f"[MEDIA] id={p.id} ({p.slug}) fields={fields}")
                url_changes += 1
                if args.apply:
                    p.save(update_fields=fields)

        if not args.apply:
            transaction.set_rollback(True)

    print(f"Summary (apply={args.apply}): order_changes={order_changes}, url_changes={url_changes}")

if __name__ == "__main__":
    main()
