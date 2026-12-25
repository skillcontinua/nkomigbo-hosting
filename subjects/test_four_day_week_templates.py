# C:\hosting\nkomigbo_hosting\subjects\test_four_day_week_templates.py
from django.test import Client, SimpleTestCase, TestCase

from subjects.four_day_week_monographs import FOUR_DAY_MONOGRAPHS


class FourDayWeekTemplateTests(TestCase):
    DAYS = ("eke", "orie", "afo", "nkwo")

    def setUp(self):
        self.client = Client()

    def test_master_and_day_overviews_render_cleanly(self):
        resp = self.client.get("/subjects/odinala/four-day-week/")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("observation", resp.content.decode("utf-8").lower())

        for day in self.DAYS:
            url = f"/subjects/odinala/four-day-week/{day}/"
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f"Failed for {url}")
            html = resp.content.decode("utf-8")
            self.assertIn("monograph-enrichment", html)
            self.assertNotIn("Verified Archive Extracts", html)
            self.assertIn("observation", html.lower())

        eke_html = self.client.get("/subjects/odinala/four-day-week/eke/").content.decode("utf-8")
        self.assertIn("<audio", eke_html)

    def test_monograph_topics_and_sources_extracts_visibility(self):
        for day in self.DAYS:
            sections = FOUR_DAY_MONOGRAPHS[day]["sections"]
            for topic, section in sections.items():
                url = f"/subjects/odinala/four-day-week/{day}/monographs/{topic}/"
                resp = self.client.get(url)
                self.assertEqual(resp.status_code, 200, f"Failed for {url}")
                html = resp.content.decode("utf-8")
                self.assertIn("observation", html.lower())

                if topic == "sources" and section.get("source_extracts"):
                    self.assertIn("Verified Archive Extracts", html)
                else:
                    self.assertNotIn("Verified Archive Extracts", html)

class FourDayEnrichmentProvenanceTests(SimpleTestCase):
    def test_element_enrichment_nfc_provenance_and_media(self):
        import json
        import pathlib
        import unicodedata
        from subjects.four_day_week_monographs import load_element_enrichment

        path = pathlib.Path(__file__).resolve().parent / "four_day_monograph_enrichment.json"
        if not path.exists():
            self.skipTest("four_day_monograph_enrichment.json not found")

        payload = json.loads(path.read_text(encoding="utf-8"))
        elements = payload.get("elements") or {}
        for day in ("eke", "orie", "afo", "nkwo"):
            data = load_element_enrichment(day, path)
            self.assertEqual(data["canonical_name"], unicodedata.normalize("NFC", data["canonical_name"]))
            self.assertTrue(data.get("provenance_status"), f"Missing provenance_status for {day}")

            for bucket in ("deities", "symbols"):
                for item in data.get(bucket) or []:
                    if isinstance(item, dict):
                        prov_val = item.get("provenance_status") or item.get("status") or item.get("provenance") or item.get("source_ref"); self.assertTrue(prov_val, f"Missing {bucket} provenance on {day}: {list(item.keys())}")

            for media in data.get("media") or []:
                rel = (media.get("path") or media.get("static_path") or media.get("src") or media.get("url") or media.get("file")) if isinstance(media, dict) else str(media)
                self.assertTrue(rel, f"Empty media path on {day}")
                raw_elem = elements.get(day) or {}
                if raw_elem.get("media"):
                    from django.conf import settings
                    from django.contrib.staticfiles import finders
                    from django.conf import settings
                    from django.contrib.staticfiles import finders
                    clean_rel = rel.lstrip("/")
                    roots = [pathlib.Path(d) for d in getattr(settings, "STATICFILES_DIRS", [])]
                    if getattr(settings, "STATIC_ROOT", None):
                        roots.append(pathlib.Path(settings.STATIC_ROOT))
                    base_candidates = [clean_rel]
                    for prefix in ("images/", "subjects/"):
                        if not clean_rel.startswith(prefix):
                            base_candidates.append(prefix + clean_rel)
                    candidates = []
                    for c in base_candidates:
                        for variant in (c, c.replace("-", "_"), c.replace("_", "-")):
                            if variant not in candidates:
                                candidates.append(variant)
                    found = any(
                        (root / cand).exists() or bool(finders.find(cand))
                        for root in roots
                        for cand in candidates
                    )
                    self.assertTrue(found, f"Missing static media for {day}: {rel}")
