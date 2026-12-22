# C:\hosting\nkomigbo_hosting\subjects\test_sitemap_and_monograph_tests.py
import xml.etree.ElementTree as ET
from django.test import Client, TestCase
from django.urls import reverse
from subjects.four_day_week_monographs import FOUR_DAY_MONOGRAPHS


class NkomigboSeoAndMonographTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_robots_and_sitemap_xml(self):
        robots = self.client.get("/robots.txt")
        self.assertEqual(robots.status_code, 200)
        self.assertIn("text/plain", robots["Content-Type"])

        sitemap = self.client.get("/sitemap.xml")
        self.assertEqual(sitemap.status_code, 200)
        root = ET.fromstring(sitemap.content)
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        url_nodes = root.findall("sm:url", ns)
        self.assertGreater(len(url_nodes), 0)

        expected_base = "http://testserver"
        locs = []
        for url_el in url_nodes:
            loc_el = url_el.find("sm:loc", ns)
            self.assertIsNotNone(loc_el)
            loc_text = (loc_el.text or "").strip()
            self.assertTrue(loc_text, "Empty <loc> found in sitemap.xml")
            self.assertTrue(
                loc_text.startswith(f"{expected_base}/"),
                msg=f"Unexpected sitemap host in {loc_text}",
            )
            locs.append(loc_text)

        for suffix in (
            "/subjects/odinala/moon-phases/",
            "/subjects/odinala/moon-phases/significance/",
            "/subjects/odinala/moon-phases/vocations/",
            "/subjects/odinala/four-day-week/eke/rituals/",
        ):
            self.assertIn(f"{expected_base}{suffix}", locs)

    def test_calculator_and_moon_phases_routes(self):
        calc = self.client.get("/amuzhi/calculator/?date=2026-12-21")
        self.assertEqual(calc.status_code, 200)

        for name in (
            "subjects:moon_phases_overview",
            "subjects:moon_phases_significance",
            "subjects:moon_phases_vocations",
        ):
            resp = self.client.get(reverse(name))
            self.assertEqual(resp.status_code, 200)

        voc_html = self.client.get(reverse("subjects:moon_phases_vocations")).content.decode(
            "utf-8", errors="replace"
        )

        moon_alias = self.client.get("/moon_phases/")
        self.assertEqual(moon_alias.status_code, 301)
        self.assertEqual(moon_alias["Location"], reverse("subjects:moon_phases_overview"))

        self.assertNotIn("{'new-moon':", voc_html)

    def test_all_four_day_monograph_routes(self):
        for day, data in FOUR_DAY_MONOGRAPHS.items():
            for topic, section in data.get("sections", {}).items():
                url = reverse(
                    "subjects:four_day_monograph_detail",
                    kwargs={"day": day, "topic": topic},
                )
                resp = self.client.get(url)
                self.assertEqual(resp.status_code, 200, msg=f"Failed {url}")

                html = resp.content.decode("utf-8", errors="replace")
                expected_extracts = section.get("source_extracts", [])
                if topic == "sources" and expected_extracts:
                    self.assertIn("Verified Archive Extracts", html, msg=f"Missing extracts heading on {url}")
                    self.assertEqual(
                        html.count("list-group-item"),
                        len(expected_extracts),
                        msg=f"Extract item count mismatch on {url}",
                    )
                else:
                    self.assertNotIn("Verified Archive Extracts", html, msg=f"Unexpected extracts heading on {url}")