import json
from pathlib import Path
import re
import unittest
from urllib.parse import urlparse

BASE = Path(__file__).resolve().parents[1]

class SkillContract(unittest.TestCase):
    def setUp(self):
        self.skill = (BASE / "SKILL.md").read_text()
        self.graph = json.loads((BASE / "references" / "patterns.json").read_text())

    def test_skill_metadata(self):
        self.assertRegex(self.skill, r"^---\nname: deckinstinct\ndescription: [^\n]{15,1024}\n---")
        self.assertIn("read-only at runtime", self.skill)

    def test_local_references_exist(self):
        links = re.findall(r"\]\((references/[^)]+)\)", self.skill)
        self.assertGreaterEqual(len(links),5)
        for link in links: self.assertTrue((BASE/link).is_file(), link)

    def test_patterns_are_unique_and_actionable(self):
        patterns = self.graph["patterns"]
        ids = [p["id"] for p in patterns]
        self.assertEqual(len(ids),len(set(ids)))
        self.assertGreaterEqual(len(ids),20)
        for p in patterns:
            self.assertRegex(p["id"],r"^[a-z]+(?:-[a-z]+)+$")
            self.assertTrue(p["intents"])
            for key in ("when","decision","exception"):
                self.assertGreater(len(p[key]),20, p["id"])
            self.assertTrue(all(e in self.graph["evidence"] for e in p["evidence"]))

    def test_evidence_is_previews_not_embedded_artwork(self):
        self.assertEqual(len(self.graph["evidence"]),30)
        for row in self.graph["evidence"].values():
            parsed=urlparse(row["url"])
            self.assertEqual(parsed.scheme,"https")
            self.assertRegex(parsed.hostname,r"^(i\.pinimg\.com|(www\.)?pinterest\.[a-z.]+)$")
            self.assertEqual(row["scope"],"multi-slide preview only")

    def test_example_has_licensed_assets_and_identical_input(self):
        d=BASE/"examples"/"rail-freight"
        slides=json.loads((d/"brief.json").read_text())["slides"]
        self.assertEqual(len(slides),3)
        self.assertEqual(len({r["image"] for r in slides if "image" in r}),2)
        for r in slides:
            self.assertTrue(r["source"].startswith("https://"))
            self.assertTrue(r["credit"])
        for media in json.loads((d/"media.json").read_text()).values():
            self.assertRegex(media["sha256"],r"^[0-9a-f]{64}$")

if __name__ == "__main__":
    unittest.main()
