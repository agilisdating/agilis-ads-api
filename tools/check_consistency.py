#!/usr/bin/env python3
"""Check that the public descriptions of the Agilis Advertising API agree with each other.

It reads:
  - the live API index, https://www.agilis.dating/apis.yml
  - the live MCP server card, https://ads.agilis.dating/.well-known/mcp/server-card.json
  - this repository's MCP Registry entry, mcp/server.json
  - the README of each of the seven official SDKs, from its default branch on GitHub

and fails when one of them contradicts the shared facts:
  - the product is the "Agilis Advertising API", never a "dating API";
  - a Live change is paid from the balance of the person who owns the API key (or signed in).
    The Organisation balance is the total of everyone's balances, not the account that pays;
  - the version of mcp/server.json is the version the live server card reports;
  - the seven SDKs listed in apis.yml are the seven official SDK repositories.

It also checks each SDK README against the README standard (title, links, section order).
Those findings are warnings unless --require-readme-standard is given.

Standard library only, apart from PyYAML for apis.yml.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

import yaml

USER_AGENT = "agilis-ads-api-consistency/1.0 (+https://github.com/agilisdating/agilis-ads-api)"

APIS_YML = "https://www.agilis.dating/apis.yml"
SERVER_CARD = "https://ads.agilis.dating/.well-known/mcp/server-card.json"
README_URL = "https://raw.githubusercontent.com/agilisdating/{repo}/{ref}/README.md"

SDK_REPOS = [
    "agilis-ads-node",
    "agilis-ads-python",
    "agilis-ads-php",
    "agilis-ads-dotnet",
    "agilis-ads-java",
    "agilis-ads-go",
    "agilis-ads-ruby",
]

DEVELOPER_HUB = "https://www.agilis.dating/business/developers"
SDKS_PAGE = "https://www.agilis.dating/business/developers/sdks"
MCP_PAGE = "https://www.agilis.dating/business/developers/mcp"
API_REFERENCE = "https://www.agilis.dating/api-doc"

# The README standard: these sections, in this order. Other sections may sit between them.
README_SECTIONS = [
    "Requirements",
    "Install",
    "Quick start (Test mode)",
    "Live mode",
    "Errors",
    "Other SDKs and the MCP server",
]

# Names the product must never be given.
FORBIDDEN_NAMES = [
    re.compile(r"\b(Agilis\s+)?dating\s+API\b", re.IGNORECASE),
]

# A balance named after the organisation or the business...
ORG_BALANCE = re.compile(
    r"\b(organi[sz]ation'?s?|business'?s?|company'?s?)\s+(own\s+)?balance\b", re.IGNORECASE
)
# ...in a sentence about paying for something...
PAYMENT_WORDS = re.compile(
    r"\b(pa(id|y|ys|ying)|deduct\w*|charg\w*|debit\w*|taken|spend\w*|cost\w*)\b", re.IGNORECASE
)
# ...contradicts the facts unless the sentence says it is everyone's balances added together.
TOTAL_OF_EVERYONE = re.compile(r"everyone'?s\s+balances", re.IGNORECASE)


class Findings:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")
        print(f"::error title={where}::{message}")

    def warning(self, where: str, message: str) -> None:
        self.warnings.append(f"{where}: {message}")
        print(f"::warning title={where}::{message}")


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310 (fixed https URLs)
        return response.read().decode("utf-8")


def strings(value: object) -> list[str]:
    """Every string inside a parsed JSON or YAML document."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in strings(v)]
    return []


def sentences(text: str) -> list[str]:
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)  # code is not prose
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n\s*\n|\n\s*[-*|]", text) if s.strip()]


def check_wording(where: str, text: str, findings: Findings) -> None:
    for pattern in FORBIDDEN_NAMES:
        for match in pattern.finditer(text):
            findings.error(where, f'calls the product "{match.group(0)}": it is the Agilis Advertising API.')
    for sentence in sentences(text):
        if ORG_BALANCE.search(sentence) and PAYMENT_WORDS.search(sentence) and not TOTAL_OF_EVERYONE.search(sentence):
            short = sentence if len(sentence) <= 200 else sentence[:197] + "..."
            findings.error(
                where,
                "says a payment comes from the organisation's balance. A Live change is paid from the "
                "balance of the person who owns the API key; the Organisation balance is the total of "
                f"everyone's balances. Sentence: {short}",
            )


def check_readme_standard(where: str, text: str, findings: Findings, strict: bool) -> None:
    report = findings.error if strict else findings.warning
    first = next((line for line in text.splitlines() if line.startswith("# ")), "")
    if not first.startswith("# Agilis Advertising API"):
        report(where, f'the title should start "# Agilis Advertising API", not "{first[2:]}".')
    for url in (DEVELOPER_HUB, SDKS_PAGE, MCP_PAGE, API_REFERENCE):
        if url not in text:
            report(where, f"does not link {url}.")
    headings = [line[3:].strip() for line in text.splitlines() if line.startswith("## ")]
    found = [h for h in headings if h in README_SECTIONS]
    missing = [h for h in README_SECTIONS if h not in headings]
    if missing:
        report(where, "is missing the section(s): " + ", ".join(missing) + ".")
    elif found != README_SECTIONS:
        report(where, "has the standard sections out of order: " + ", ".join(found) + ".")
    others = [repo for repo in SDK_REPOS if repo not in where]
    unlinked = [repo for repo in others if f"github.com/agilisdating/{repo}" not in text]
    if unlinked:
        report(where, "does not link the other SDK(s): " + ", ".join(unlinked) + ".")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--server-json", default=str(pathlib.Path(__file__).resolve().parent.parent / "mcp" / "server.json"))
    parser.add_argument("--ref", default="main", help="the SDK branch whose README is read (default: main)")
    parser.add_argument("--require-readme-standard", action="store_true",
                        help="fail, instead of warning, when an SDK README does not follow the README standard")
    args = parser.parse_args()

    findings = Findings()

    # The live API index.
    try:
        apis = yaml.safe_load(fetch(APIS_YML))
    except (urllib.error.URLError, yaml.YAMLError) as exc:
        findings.error("apis.yml", f"could not be read: {exc}")
        apis = None
    if apis is not None:
        check_wording("apis.yml", "\n\n".join(strings(apis)), findings)
        main_api = next((a for a in apis.get("apis", []) if a.get("name") == "Agilis Advertising API"), None)
        if main_api is None:
            findings.error("apis.yml", 'has no API named "Agilis Advertising API".')
        else:
            listed = sorted(
                p["url"].rstrip("/").rsplit("/", 1)[-1]
                for p in main_api.get("properties", [])
                if p.get("type") == "SDK" and "github.com/agilisdating/" in p.get("url", "")
            )
            if listed != sorted(SDK_REPOS):
                findings.error("apis.yml", f"lists the SDK repositories {listed}, not the seven official ones {sorted(SDK_REPOS)}.")
            urls = {p.get("type"): p.get("url") for p in main_api.get("properties", [])}
            for kind, expected in (("DeveloperPortal", DEVELOPER_HUB), ("SDKs", SDKS_PAGE), ("x-mcp-setup", MCP_PAGE)):
                if urls.get(kind) != expected:
                    findings.error("apis.yml", f"{kind} is {urls.get(kind)!r}, expected {expected}.")

    # The live server card and the registry entry.
    server_json = json.loads(pathlib.Path(args.server_json).read_text(encoding="utf-8"))
    check_wording("mcp/server.json", "\n\n".join(strings(server_json)), findings)
    try:
        card = json.loads(fetch(SERVER_CARD))
    except (urllib.error.URLError, json.JSONDecodeError) as exc:
        findings.error("server card", f"could not be read: {exc}")
        card = None
    if card is not None:
        check_wording("server card", "\n\n".join(strings(card)), findings)
        if card.get("version") != server_json.get("version"):
            findings.error(
                "mcp/server.json",
                f"has version {server_json.get('version')}, but the live server card reports {card.get('version')}. "
                "Raise them together (see mcp/README.md).",
            )
        if card.get("name") != server_json.get("name"):
            findings.error("mcp/server.json", f"is named {server_json.get('name')!r}, the server card {card.get('name')!r}.")

    # The SDK READMEs.
    for repo in SDK_REPOS:
        where = f"{repo} README ({args.ref})"
        try:
            readme = fetch(README_URL.format(repo=repo, ref=args.ref))
        except urllib.error.URLError as exc:
            findings.error(where, f"could not be read: {exc}")
            continue
        check_wording(where, readme, findings)
        check_readme_standard(where, readme, findings, args.require_readme_standard)

    print()
    print(f"{len(findings.errors)} contradiction(s), {len(findings.warnings)} warning(s).")
    return 1 if findings.errors else 0


if __name__ == "__main__":
    sys.exit(main())
