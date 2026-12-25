import json
import pathlib
import tempfile
from unittest import mock

from django.test import TestCase

from subjects import art_manifest
from subjects.models import Subject


class ArtManifestTests(TestCase):
    def test_load_art_manifest_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = pathlib.Path(tmp) / "art_manifest.json"
            with mock.patch.object(art_manifest, "MANIFEST_PATH", missing):
                self.assertEqual(art_manifest.load_art_manifest(), [])

    def test_load_and_group_art_collections_from_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest_file = pathlib.Path(tmp) / "art_manifest.json"
            payload = {
                "entries": [
                    {
                        "rel": "art/art1.jpg",
                        "collection_slug": "bronzes-and-metalwork",
                        "collection_title": "Igbo-Ukwu & Metalwork",
                        "folder": "art",
                        "sha256_12": "959d57ddedcf",
                        "provenance_status": "staged_unverified",
                        "archive_refs": [],
                    },
                    {
                        "rel": "masks/mask1.jfif",
                        "collection_slug": "masquerades-and-masks",
                        "collection_title": "Masks & Masquerade Forms",
                        "folder": "masks",
                        "sha256_12": "aeda79e94cbd",
                        "provenance_status": "staged_unverified",
                        "archive_refs": [],
                    },
                ]
            }
            manifest_file.write_text(json.dumps(payload), encoding="utf-8")
            with mock.patch.object(art_manifest, "MANIFEST_PATH", manifest_file):
                rows = art_manifest.load_art_manifest()
                groups = art_manifest.group_art_collections(rows)
            self.assertEqual(len(rows), 2)
            self.assertEqual(
                [g["collection_slug"] for g in groups],
                ["bronzes-and-metalwork", "masquerades-and-masks"],
            )

    def test_art_subject_hub_renders_cleanly(self):
        Subject.objects.create(name="Igbo Art", slug="art")
        resp = self.client.get("/subjects/art/")
        self.assertEqual(resp.status_code, 200)
