# C:\hosting\nkomigbo_hosting\subjects\test_four_day_week_templates.py
from django.test import Client, TestCase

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