"""Broad residual scan of a Branch A folder: betting or market words near odds-like numbers.

Deliberately wider and built differently from the cleaner, to catch what its rules miss.
Usage: python -I residual_odds_scan.py <campaign_prematch_dir> <hits_output.txt>
"""

import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

BROAD_TERMS = re.compile(
    r"quot\w*|\bcotes?\b|cuota\w*|\bodds?\b|\btips?\b|\bbet\w*|bookm\w*|\bpunt\w*|pronos\w*"
    r"|scomm\w*|wager\w*|\bstakes?\b|favou?rit\w*|\bmarket\w*|\bprices?\b|bonus\w*|18\+"
    r"|responsab\w*|kalshi|implied|probabilit\w*|chances? of|\bunder\b|\bover\b|handicap"
    r"|\b1x2\b|\bbtts\b|both teams to score|correct score|value bet",
    re.IGNORECASE,
)
# Signals that betray betting content on their own, without any number next to them.
STANDALONE_TERMS = re.compile(
    r"\b\w*\d\w*bet\b|\b\w+bet\b|@\w+|telegram|whatsapp|offre de bienvenue|welcome offer"
    r"|welcome bonus|\bparis?\b(?! saint| fc| sg)|parier|parieur\w*|tipster\w*|scommess\w*"
    r"|pronostic\w*|pron[óo]stico\w*|apuesta\w*|aposta\w*|bookmaker\w*|\bbookies?\b|\bodds\b",
    re.IGNORECASE,
)
ODDS_NUMBER = re.compile(r"(?<![\d.,:/])(?:[1-9]|1\d)[.,]\d{1,2}(?![\d.,:/])|(?<!\d)\d{1,2}\s?%")
WINDOW = 60
XML_NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def file_texts(path: Path):
    if path.suffix in {".md", ".txt", ".json"}:
        yield "", path.read_text(encoding="utf-8", errors="replace")
    elif path.suffix == ".xlsx":
        with zipfile.ZipFile(path) as workbook:
            for name in workbook.namelist():
                if name.startswith("xl/worksheets/sheet") or name == "xl/sharedStrings.xml":
                    root = ElementTree.fromstring(workbook.read(name))
                    for node in root.iter(f"{XML_NS}t"):
                        if node.text:
                            yield name, node.text


def suspicious_terms(text: str):
    """Yield (kind, match) for standalone signals and for broad terms near an odds-like number."""
    for term in STANDALONE_TERMS.finditer(text):
        yield "seul", term
    numbers = [m.start() for m in ODDS_NUMBER.finditer(text)]
    for term in BROAD_TERMS.finditer(text):
        if any(abs(term.start() - n) <= WINDOW for n in numbers):
            yield "chiffre", term


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    root = Path(sys.argv[1])
    term_counter: Counter[str] = Counter()
    hits = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        for part, text in file_texts(path):
            for kind, term in suspicious_terms(text):
                term_counter[f"{kind}:{term.group(0).lower()}"] += 1
                context = text[max(0, term.start() - 90) : term.end() + 90].replace("\n", " ")
                label = f"{kind}:{term.group(0)}"
                hits.append(f"{path.relative_to(root)} {part} [{label}] ...{context}...")
    print(f"hits: {len(hits)}")
    print("terms:", term_counter.most_common(60))
    Path(sys.argv[2]).write_text("\n".join(hits), encoding="utf-8")


if __name__ == "__main__":
    main()
