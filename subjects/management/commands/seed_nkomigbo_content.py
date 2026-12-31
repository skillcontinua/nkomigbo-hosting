# C:\hosting\nkomigbo_hosting\subjects\management\commands\seed_nkomigbo_content.py
import json
from pathlib import Path

from django.core.management.base import BaseCommand
from subjects.models import Subject, Page
from core.views import SUBJECTS_22
from .seed_data import ENRICHED_PAGES


class Command(BaseCommand):
    help = "Unify the 24 canonical subjects and seed rich reference pages across Nkomigbo."

    def _upsert_page_safe(
        self,
        subj: Subject,
        slug: str,
        title: str,
        subtitle: str,
        content: str,
        sources: str,
        order: int,
        content_enhanced: str | None = None,
    ) -> str | None:
        existing = Page.objects.filter(subject=subj, slug=slug).first()
        target_order = order

        if existing is None:
            conflict = Page.objects.filter(subject=subj, order=target_order).first()
            if conflict is not None:
                self.stdout.write(
                    self.style.WARNING(
                        f"Order collision for {subj.slug}:{slug} at order={target_order} "
                        f"(held by {conflict.slug}); skipping insert to protect DB."
                    )
                )
                return None
        else:
            conflict = (
                Page.objects.filter(subject=subj, order=target_order)
                .exclude(pk=existing.pk)
                .first()
            )
            if conflict is not None:
                self.stdout.write(
                    self.style.WARNING(
                        f"Order collision for {subj.slug}:{slug} at order={target_order} "
                        f"(held by {conflict.slug}); keeping order={existing.order}."
                    )
                )
                target_order = existing.order

        defaults = {
            "title": title,
            "subtitle": subtitle,
            "content": content,
            "sources": sources,
            "order": target_order,
            "is_published": True,
        }
        if content_enhanced is not None:
            defaults["content_enhanced"] = content_enhanced

        _, created = Page.objects.update_or_create(
            subject=subj,
            slug=slug,
            defaults=defaults,
        )
        return "created" if created else "updated"

    def handle(self, *args, **options):
        canonical_slugs = {item["slug"] for item in SUBJECTS_22}

        # 1. Hide legacy duplicate subjects that have 0 pages so /subjects/ shows the clean canonical list
        hidden_count = 0
        for legacy in Subject.objects.exclude(slug__in=canonical_slugs):
            if Page.objects.filter(subject=legacy).count() == 0 and legacy.is_public:
                legacy.is_public = False
                legacy.save(update_fields=["is_public"])
                hidden_count += 1

        # 2. Ensure all canonical subjects exist in exact group order
        subject_map = {}
        for idx, item in enumerate(SUBJECTS_22, 1):
            subj, _ = Subject.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "description": item["desc"],
                    "order": idx,
                    "is_public": True,
                },
            )
            subject_map[item["slug"]] = subj

        # 3. Seed enriched pages idempotently from seed_data domain modules
        created_pages = 0
        updated_pages = 0
        for subj_slug, pages in ENRICHED_PAGES.items():
            subj = subject_map.get(subj_slug)
            if not subj:
                self.stdout.write(
                    self.style.WARNING(f"Skipping unknown subject slug: {subj_slug}")
                )
                continue
            for pdata in pages:
                status = self._upsert_page_safe(
                    subj=subj,
                    slug=pdata["slug"],
                    title=pdata["title"],
                    subtitle=pdata["subtitle"],
                    content=pdata["content"],
                    sources=pdata["sources"],
                    order=pdata["order"],
                )
                if status == "created":
                    created_pages += 1
                elif status == "updated":
                    updated_pages += 1

        # 3b. Load exported legacy pages (History, Religion, original Culture & Language Evolution)
        fixture_file = Path(__file__).resolve().parents[2] / "fixtures" / "legacy_pages.json"
        if fixture_file.exists():
            legacy_items = json.loads(fixture_file.read_text(encoding="utf-8"))
            for item in legacy_items:
                subj = subject_map.get(item["subject_slug"])
                if not subj:
                    continue
                status = self._upsert_page_safe(
                    subj=subj,
                    slug=item["slug"],
                    title=item["title"],
                    subtitle=item.get("subtitle", ""),
                    content=item.get("content", ""),
                    sources=item.get("sources", ""),
                    order=item.get("order", 1),
                    content_enhanced=item.get("content_enhanced", ""),
                )
                if status == "created":
                    created_pages += 1
                elif status == "updated":
                    updated_pages += 1

        # Ensure removed duplicate stub does not reappear in language1
        Page.objects.filter(
            subject__slug="language1",
            slug="nsibidi-and-ndebe-indigenous-writing-systems",
        ).delete()

        # 4. Sync accurate page_count on all canonical subjects
        for subj in subject_map.values():
            real_count = Page.objects.filter(subject=subj, is_published=True).count()
            subj.page_count = real_count
            subj.save(update_fields=["page_count"])

        self.stdout.write(
            self.style.SUCCESS(
                f"Done: {len(subject_map)} public subjects, {hidden_count} empty legacy duplicates hidden, "
                f"{created_pages} pages created, {updated_pages} pages updated. "
                f"Total published pages: {Page.objects.filter(is_published=True).count()}."
            )
        )