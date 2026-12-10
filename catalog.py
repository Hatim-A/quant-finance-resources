"""Query the research catalog and build its GitHub-readable directory."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections.abc import Iterable, Sequence
from dataclasses import asdict, dataclass, fields
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
CATEGORIES = {
    "market-data": "Market data and filings",
    "macro": "Economic indicators and vintages",
    "simulation": "Backtesting and paper trading",
    "analytics": "Pricing, portfolio and risk analytics",
    "research": "News, papers and research",
}
INTERFACES = ("api", "dataset", "library", "spreadsheet", "web")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
HOST = re.compile(r"(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,63}", re.IGNORECASE)


@dataclass(frozen=True)
class Resource:
    id: str
    name: str
    category: str
    interface: str
    tags: tuple[str, ...]
    url: str
    use: str
    caveat: str

    def matches(self, terms: Sequence[str]) -> bool:
        searchable = " ".join(
            (
                self.name,
                self.id,
                self.category,
                self.interface,
                *self.tags,
                self.use,
                self.caveat,
            )
        ).casefold()
        return all(term.casefold() in searchable for term in terms)


def unique_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def plain_text(value: object, field: str) -> str:
    if (
        not isinstance(value, str)
        or not value
        or value.strip() != value
        or not value.isprintable()
    ):
        raise ValueError(
            f"{field} must be nonempty, single-line text without surrounding spaces"
        )
    return value


def canonical_url(value: str) -> str:
    # The Markdown renderer uses angle-bracket destinations. Reject delimiters
    # and encoded control characters before rendering a contributor's URL.
    if re.search(
        r'[\s<>|"\\\x00-\x1f]|%(?:0[0-9a-f]|1[0-9a-f]|7f)', value, re.IGNORECASE
    ):
        raise ValueError("url contains an unsafe delimiter or control character")
    parsed = urlsplit(value)
    if (
        parsed.scheme != "https"
        or not HOST.fullmatch(parsed.netloc)
        or parsed.username is not None
    ):
        raise ValueError(
            "url must use HTTPS and a DNS hostname without credentials or a port"
        )
    return parsed._replace(
        netloc=parsed.netloc.lower(), path=parsed.path.rstrip("/")
    ).geturl()


def parse_row(raw: object) -> Resource:
    if not isinstance(raw, dict) or set(raw) != {f.name for f in fields(Resource)}:
        raise ValueError("expected exactly the documented resource fields")
    values = {
        key: plain_text(value, key) for key, value in raw.items() if key != "tags"
    }
    if not SLUG.fullmatch(values["id"]):
        raise ValueError("id must be a lowercase hyphenated slug")
    if values["category"] not in CATEGORIES or values["interface"] not in INTERFACES:
        raise ValueError("unknown category or interface")
    canonical_url(values["url"])
    tags = raw["tags"]
    if not isinstance(tags, list) or not tags:
        raise ValueError("tags must be a nonempty list")
    checked = tuple(plain_text(tag, "tag") for tag in tags)
    if len({tag.casefold() for tag in checked}) != len(checked):
        raise ValueError("duplicate tag")
    return Resource(tags=checked, **values)


def load_catalog(path: Path) -> list[Resource]:
    raw = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    if not isinstance(raw, list) or not raw:
        raise ValueError("catalog must be a nonempty array")
    resources = []
    ids: set[str] = set()
    urls: set[str] = set()
    for number, row in enumerate(raw, start=1):
        try:
            item = parse_row(row)
            url = canonical_url(item.url)
            if item.id in ids or url in urls:
                raise ValueError(f"duplicate id or URL for {item.id}")
        except ValueError as exc:
            raise ValueError(f"record {number}: {exc}") from exc
        ids.add(item.id)
        urls.add(url)
        resources.append(item)
    return sorted(resources, key=lambda r: (r.name.casefold(), r.id))


def cell(text: str) -> str:
    # Escape HTML and inline Markdown syntax inside generated GFM tables.
    return re.sub(r"([\\\[\]|*_`~])", r"\\\1", html.escape(text, quote=False))


def render(resources: Iterable[Resource]) -> str:
    rows = sorted(resources, key=lambda r: (r.name.casefold(), r.id))
    lines = [
        "# Resource directory",
        "",
        (
            "Generated from [resources.json](data/resources.json). "
            "See the [research guide](README.md) for query examples and inclusion criteria."
        ),
        "",
    ]
    for key, title in CATEGORIES.items():
        subset = [r for r in rows if r.category == key]
        lines.extend(
            [
                f"## {title}",
                "",
                "| Resource | Interface | Research use | Check before use |",
                "| --- | --- | --- | --- |",
            ]
        )
        for r in subset:
            lines.append(
                f"| [{cell(r.name)}](<{r.url}>) | {r.interface} | {cell(r.use)} | {cell(r.caveat)} |"
            )
        lines.append("")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search", help="filter the catalog offline")
    search.add_argument(
        "terms", nargs="*", help="case-insensitive terms, all of which must match"
    )
    search.add_argument("--category", choices=CATEGORIES)
    search.add_argument("--interface", choices=INTERFACES)
    search.add_argument(
        "--json", action="store_true", help="emit complete machine-readable records"
    )
    commands.add_parser(
        "check", help="validate records and compare the generated directory"
    )
    commands.add_parser("build", help="validate records and regenerate CATALOG.md")
    return parser


def main(argv: Sequence[str] | None = None, root: Path = ROOT) -> int:
    args = build_parser().parse_args(argv)
    try:
        rows = load_catalog(root / "data/resources.json")
        directory = root / "CATALOG.md"
        if args.command == "build":
            directory.write_text(render(rows), encoding="utf-8")
        elif args.command == "check":
            if not directory.is_file() or directory.read_text(
                encoding="utf-8"
            ) != render(rows):
                raise ValueError(
                    "CATALOG.md is missing or stale. Run python catalog.py build."
                )
            print(f"Validated {len(rows)} resources and CATALOG.md.")
        else:
            found = [
                r
                for r in rows
                if (not args.category or r.category == args.category)
                and (not args.interface or r.interface == args.interface)
                and r.matches(args.terms)
            ]
            if args.json:
                print(
                    json.dumps([asdict(r) for r in found], indent=2, ensure_ascii=False)
                )
            else:
                for r in found:
                    print(
                        f"{r.name} [{r.interface}]\n  {r.use}\n  {r.caveat}\n  {r.url}"
                    )
                if not found:
                    print("No matching resources.")
    except (OSError, ValueError) as exc:
        print(f"Catalog error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
