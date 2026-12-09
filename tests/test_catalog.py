import contextlib
import io
import json
import tempfile
import unittest
from dataclasses import asdict
from pathlib import Path

import catalog


class CatalogTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "data").mkdir()
        self.file = self.root / "data/resources.json"
        self.row = {
            "id": "risk-tool",
            "name": "Risk Tool",
            "category": "analytics",
            "interface": "library",
            "tags": ["Python", "portfolio"],
            "url": "https://example.org/tool",
            "use": "Analyze returns.",
            "caveat": "Check units.",
        }

    def write(self, data: object) -> None:
        self.file.write_text(json.dumps(data), encoding="utf-8")

    def run_cli(self, *args: str) -> tuple[int, str, str]:
        output, errors = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
            status = catalog.main(args, self.root)
        return status, output.getvalue(), errors.getvalue()

    def test_integrity_and_round_trip(self) -> None:
        self.write([self.row])
        self.assertEqual(self.run_cli("build"), (0, "", ""))
        self.assertEqual(
            self.run_cli("check"), (0, "Validated 1 resources and CATALOG.md.\n", "")
        )
        entry = catalog.load_catalog(self.file)[0]
        self.assertEqual(json.loads(json.dumps(asdict(entry))), self.row)

    def test_search_combines_filters(self) -> None:
        self.write(
            [
                self.row,
                {
                    **self.row,
                    "id": "other",
                    "name": "Other",
                    "url": "https://a.org",
                    "category": "macro",
                },
            ]
        )
        status, text, _ = self.run_cli(
            "search",
            "--category",
            "analytics",
            "--interface",
            "library",
            "pYTH",
            "UNITS",
            "--json",
        )
        self.assertEqual(status, 0)
        self.assertEqual(json.loads(text), [self.row])
        self.assertEqual(
            json.loads(self.run_cli("search", "no matches", "--json")[1]), []
        )
        self.assertIn("No matching", self.run_cli("search", "--interface", "web")[1])
        self.assertIn("https://example.org/tool", self.run_cli("search", "python")[1])

    def test_deterministic_order(self) -> None:
        other = {**self.row, "id": "a", "name": "Alpha", "url": "https://a.org"}
        self.write([self.row, other])
        rows = catalog.load_catalog(self.file)
        self.assertEqual([r.name for r in rows], ["Alpha", "Risk Tool"])
        self.assertEqual(catalog.render(rows), catalog.render(reversed(rows)))

    def test_duplicate_detection(self) -> None:
        for patch in (
            {"url": "https://other.org"},
            {"id": "copy", "url": "https://EXAMPLE.ORG/tool/"},
        ):
            with (
                self.subTest(patch=patch),
                self.assertRaisesRegex(ValueError, "duplicate"),
            ):
                self.write([self.row, {**self.row, **patch}])
                catalog.load_catalog(self.file)

    def test_invalid_fields(self) -> None:
        cases = [
            {"name": ""},
            {"name": "two\nlines"},
            {"id": "a B"},
            {"use": 0},
            {"category": "unknown"},
            {"interface": "bot"},
            {"tags": ["FX", "fx"]},
            {"tags": []},
            {"tags": "Python"},
            {"tags": [None]},
            {"extra": False},
            {"caveat": "hidden\u202eRTL"},
        ]
        for patch in cases:
            with (
                self.subTest(patch=patch),
                self.assertRaisesRegex(ValueError, "record 1"),
            ):
                self.write([{**self.row, **patch}])
                catalog.load_catalog(self.file)

    def test_unsafe_destinations(self) -> None:
        for url in (
            "http://example.org/",
            "file:///tmp/a",
            "https://key@example.org/",
            "https://example.org:8080/x",
            "https://example.org/>foo",
            "https://example.org/%0Atext",
            "https://EXAMPLE.ORG/a b",
            "https://example.org/a|b",
            "https://.org/",
            "https://example/.org",
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                catalog.canonical_url(url)

    def test_escaped_markdown(self) -> None:
        self.write([{**self.row, "name": "a[b]", "caveat": "a | <script> **fake**"}])
        output = catalog.render(catalog.load_catalog(self.file))
        self.assertIn(r"[a\[b\]](<https://example.org/tool>)", output)
        self.assertIn(r"a \| &lt;script&gt; \*\*fake\*\*", output)

    def test_duplicate_keys_and_malformed_data(self) -> None:
        for contents in ["[]", "{}", "[{}]", "[", '{"x": 1, "x": 2}']:
            with self.subTest(contents=contents):
                self.file.write_text(contents)
                self.assertEqual(self.run_cli("check")[0], 1)

    def test_stale_or_missing_directory(self) -> None:
        self.write([self.row])
        self.assertEqual(self.run_cli("check")[0], 1)
        self.run_cli("build")
        (self.root / "CATALOG.md").write_text("hand-edited")
        status, _, errors = self.run_cli("check")
        self.assertEqual(status, 1)
        self.assertIn("missing or stale", errors)

    def test_invalid_catalog_does_not_replace_directory(self) -> None:
        self.write([self.row])
        self.run_cli("build")
        before = (self.root / "CATALOG.md").read_bytes()
        self.file.write_bytes(b"\xff")
        self.assertEqual(self.run_cli("build")[0], 1)
        self.assertEqual((self.root / "CATALOG.md").read_bytes(), before)
