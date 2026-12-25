from subjects.models import Subject

PAIRS = [
    ("esoteric", "esoterism"),
    ("lang2", "language2"),
    ("people", "persons"),
]

for left_slug, right_slug in PAIRS:
    print(f"=== {left_slug}  <-->  {right_slug} ===")
    for slug in (left_slug, right_slug):
        qs = Subject.objects.filter(slug=slug)
        if not qs.exists():
            print(f"  {slug:14} : MISSING")
            continue
        for s in qs:
            pub_pages = s.pages.filter(is_published=True).count() if hasattr(s, "pages") else -1
            all_pages = s.pages.count() if hasattr(s, "pages") else -1
            desc_len = len(s.description or "")
            print(
                f"  {s.slug:14} | id={s.id} | name={s.name!r} | is_public={s.is_public} "
                f"| pages={pub_pages}/{all_pages} | desc_len={desc_len}"
            )
