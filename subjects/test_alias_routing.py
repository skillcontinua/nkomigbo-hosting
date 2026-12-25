import json
import pathlib
from django.test import Client, TestCase


class SubjectAliasRoutingTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_alias_redirects_preserve_query_string(self):
        r_eso = self.client.get("/subjects/esoteric/?ref=nav")
        self.assertEqual(r_eso.status_code, 301)
        self.assertEqual(r_eso["Location"], "/subjects/esoterism/?ref=nav")

        r_lang = self.client.get("/subjects/language2/")
        self.assertEqual(r_lang.status_code, 301)
        self.assertEqual(r_lang["Location"], "/subjects/lang2/")

    def test_people_and_persons_remain_distinct_hubs(self):
        from subjects.models import Subject
        Subject.objects.get_or_create(slug="people", defaults={"name": "People", "is_public": True})
        Subject.objects.get_or_create(slug="persons", defaults={"name": "Persons", "is_public": True})
        self.assertEqual(self.client.get("/subjects/people/").status_code, 200)
        self.assertEqual(self.client.get("/subjects/persons/").status_code, 200)

    def test_persons_registry_has_unique_slugs_and_statuses(self):
        reg_path = pathlib.Path(__file__).resolve().parent / "_manifests" / "persons_registry.json"
        if not reg_path.exists():
            self.skipTest("Ignored local manifest not present in this environment.")
        data = json.loads(reg_path.read_text(encoding="utf-8"))
        entries = data.get("entries") or []
        slugs = [e.get("person_slug") for e in entries]
        self.assertEqual(len(slugs), len(set(slugs)))
        valid_lineage = {"documented_igbo", "diaspora_contested", "unverified_claim"}
        for entry in entries:
            self.assertIn(entry.get("lineage_status"), valid_lineage)
