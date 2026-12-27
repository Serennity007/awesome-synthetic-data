from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = build.load_catalog()

    def test_catalog_is_valid(self) -> None:
        self.assertEqual(build.validate(self.data), [])

    def test_catalog_has_depth(self) -> None:
        items = [item for section in self.data["sections"] for item in section["items"]]
        self.assertGreaterEqual(len(items), 25)
        self.assertGreaterEqual(len(self.data["sections"]), 3)
        self.assertGreaterEqual(len(self.data.get("picks", [])), 4)

    def test_all_urls_are_public_https(self) -> None:
        for section in self.data["sections"]:
            for item in section["items"]:
                self.assertTrue(item["url"].startswith("https://"), item["name"])
                self.assertNotIn(" ", item["url"], item["name"])

    def test_readmes_are_current(self) -> None:
        for lang, path in build.OUTPUTS.items():
            self.assertEqual(path.read_text(encoding="utf-8"), build.render(self.data, lang), path.name)

    def test_readmes_link_the_thirteen_part_series(self) -> None:
        self.assertEqual(len(build.SERIES), 13)
        for lang, path in build.OUTPUTS.items():
            text = path.read_text(encoding="utf-8")
            for entry in build.SERIES:
                self.assertIn(entry["url"], text, f"{path.name}: {entry['url']}")

    def test_star_formatting(self) -> None:
        self.assertEqual(build.stars(None), "—")
        self.assertEqual(build.stars(916), "916")
        self.assertEqual(build.stars(70999), "71.0k")

    def test_readme_mentions_every_item(self) -> None:
        for lang, path in build.OUTPUTS.items():
            text = path.read_text(encoding="utf-8")
            for section in self.data["sections"]:
                for item in section["items"]:
                    self.assertIn(f"[{item['name']}]({item['url']})", text, f"{path.name}: {item['name']}")

    def test_validate_rejects_duplicate_url(self) -> None:
        broken = build.load_catalog()
        broken["sections"][0]["items"][1]["url"] = broken["sections"][0]["items"][0]["url"]
        self.assertTrue(any("duplicate URL" in error for error in build.validate(broken)))

    def test_validate_rejects_unknown_pick(self) -> None:
        broken = build.load_catalog()
        broken["picks"][0]["pick"] = "Not a real entry"
        self.assertTrue(any("unknown item" in error for error in build.validate(broken)))


if __name__ == "__main__":
    unittest.main()
