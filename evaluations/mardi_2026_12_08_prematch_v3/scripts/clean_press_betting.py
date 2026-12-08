"""Mask betting content (odds, tips, bookmaker material) left in a campaign's local-press files.

Branch A press must carry zero odds and zero betting advice. The collection-side filter misses
Italian betting terms, comma-decimal odds, one-word bookmaker brands (N1Bet, 247Bet) and leaves raw
text in the Excel "*_sanitized" columns.

Rules, decided on the Excel row (full text) and mirrored on the Markdown item at the same place:
- betting headline AND betting content in the article text: the whole article is masked;
- betting headline only: the headline is masked, the text is cleaned sentence by sentence;
- otherwise every sentence carrying a betting signal is masked (split on punctuation and
  line breaks);
- sponsor names (Sky Bet Championship, Betway Premiership, bet365 Stadium) are not betting signals;
- URLs, dates and sources are kept as provenance.
Run on the untouched collected press, with --dry-run first to review every masked passage:
  python -I clean_press_betting.py <data_prematch/local_press> --report <out.json> --dry-run
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

from openpyxl import load_workbook

SPONSOR_NAMES = re.compile(
    r"sky\s*bet\s+(?:championship|league\s+(?:one|two)|efl|league)"
    r"|betway\s+(?:premiership|cup|championship)"
    r"|bet365\s+stadium|liga\s+betplay|liga\s+portugal\s+betclic"
    # The collector already replaced sponsor brands with its own tokens
    # ("[REDACTED_MARKET_DATA] Premiership"), which must not count as betting signals.
    r"|\[(?:REDACTED_MARKET_DATA|SUPPRIME_NEUTRE)\]\s+(?:premiership|stadium|championship|league|cup)",
    re.IGNORECASE,
)
STRONG_TERMS = re.compile(
    r"\bodds\b|\bbookmakers?\b|\bbookies?\b|\bbetting\b|\bbettors?\b|\bpunters?\b"
    r"|\bsportsbooks?\b|oddschecker|bet365|1xbet|william hill|paddy power|sky\s*bet|betfair"
    r"|betway|betvictor|unibet|betclic|winamax|\bsnai\b|\bsisal\b|eurobet|kalshi|\bbets?\b"
    r"|\b\w*\d\w*bet\b|@\w*(?:bet|tips?|odds|pronos)\w*|\btipsters?\b"
    r"|\bwagers?\b|\baccas?\b|accumulator|each[- ]way|parlay|moneyline|free bet"
    r"|scommesse\w*|scommettitor\w*|pronostic\w*|pron[óo]stico\w*|apuesta\w*|\bapostas?\b"
    r"|palpites?|parieurs?|meilleurs?\s+paris?\b|paris?\s+sportifs?|\bparier\b"
    r"|offre\s+de\s+bienvenue|bonus\s+de\s+bienvenue|welcome\s+(?:bonus|offer)|code\s+promo"
    r"|handicap\s+asiatique|asian\s+handicap|probabilit[àa]\s+di\s+vittoria|win\s+probabilit\w*"
    r"|probabilit[ée]s?\s+de\s+victoire|\b(?:under|over)\s+\d+[.,]5\b|\bno\s+gol\b"
    r"|\bgoal\s*/\s*no\s*goal\b|\bmultipla\b|مراهن\w*|رهان"
    r"|\[SUPPRIME_NEUTRE\]|\[REDACTED_MARKET_DATA\]",
    re.IGNORECASE,
)
CONDITIONAL_TERMS = re.compile(
    r"\bquot(?:[ae]|ato|ata|ati)\b|\bcotes?\b|\bcuotas?\b|\btips?\b|\bpicks?\b|\bpredictions?\b"
    r"|\bstakes?\b|\bpuntiamo\b|\bpuntare\b|\bprice[sd]?\b",
    re.IGNORECASE,
)
DECIMAL_ODDS = re.compile(
    r"(?<![\d.,])(?:[1-9]|1\d)[.,]\d{2}(?![\d.,])"
    r"(?!\s*(?:miliard|milion|million|billion|bn\b|m\b|%|€|euro|eur\b|£|\$|km|metri|minut|h\b))"
)
ODDS_PROXIMITY_CHARS = 50
SENTENCE_SPLIT = re.compile(r"(?<=[.!?…])[ \t]+|[ \t]*\n+[ \t]*")
# A bookmaker credit inside an interview sentence ("speaking in partnership with 247Bet") is masked
# alone, so the quote and its speaker stay readable.
SPONSOR_CLAUSE = re.compile(
    r"qui s['’]exprimait dans le cadre d['’]un partenariat avec [^\s,]+"
    r"|en partenariat avec [^\s,]+|(?:speaking )?in (?:a )?partnership with [^\s,]+",
    re.IGNORECASE,
)
MASK_SENTENCE = "[PASSAGE PARI MASQUÉ]"
MASK_CLAUSE = "[MENTION PARI MASQUÉE]"
MASK_TITLE = "[TITRE PARI MASQUÉ]"
MASK_ARTICLE = "[ARTICLE DE PARI MASQUÉ]"
MASKS = {MASK_SENTENCE, MASK_TITLE, MASK_ARTICLE}
WHOLE, TITLE_ONLY, SENTENCES = "article", "titre", "phrases"
MD_ITEM = re.compile(r"^(- \*\*\[)(.*?)(\] )(.*?)(\*\* — \*)(.+?)(\* \(`[A-Z_]+`\).*)$")
MD_EXTRACT_PREFIX = re.compile(r"^(\s*- Extrait : )(.*)$")
MD_SECTION = re.compile(r"^## (Presse_Locale_Club[12])\s*$")
TEXT_COLUMNS = ("summary_sanitized", "quotes_extracted", "article_text_sanitized")
ARTICLE_BODY_COLUMNS = ("quotes_extracted", "article_text_sanitized")


def is_betting_passage(text: str) -> bool:
    view = SPONSOR_NAMES.sub(" ", text)
    if STRONG_TERMS.search(view):
        return True
    odds_positions = [m.start() for m in DECIMAL_ODDS.finditer(view)]
    return any(
        abs(term.start() - position) <= ODDS_PROXIMITY_CHARS
        for term in CONDITIONAL_TERMS.finditer(view)
        for position in odds_positions
    )


def has_betting_sentence(text: str) -> bool:
    return any(is_betting_passage(s) for s in SENTENCE_SPLIT.split(text) if s.strip())


def mask_sentences(text: str, log: list[str], where: str) -> tuple[str, int]:
    parts = SENTENCE_SPLIT.split(text)
    separators = SENTENCE_SPLIT.findall(text)
    masked = 0
    for index, sentence in enumerate(parts):
        if not sentence.strip() or sentence.strip() in MASKS or not is_betting_passage(sentence):
            continue
        reduced = SPONSOR_CLAUSE.sub(MASK_CLAUSE, sentence)
        if reduced != sentence and not is_betting_passage(reduced):
            log.append(f"{where} [mention] :: {sentence.strip()[:220]}")
            parts[index] = reduced
        else:
            log.append(f"{where} [phrase] :: {sentence.strip()[:220]}")
            parts[index] = MASK_SENTENCE
        masked += 1
    tail = zip(separators, parts[1:], strict=True)
    return parts[0] + "".join(sep + part for sep, part in tail), masked


def decide(title: str, body_texts: list[str]) -> str:
    if not is_betting_passage(title):
        return SENTENCES
    return WHOLE if any(has_betting_sentence(t) for t in body_texts) else TITLE_ONLY


def clean_row(values: dict, log: list[str], where: str) -> tuple[str, dict, int]:
    """Return the row decision, the replaced cell values and the number of masks."""
    title = values.get("title_sanitized") or ""
    decision = decide(title, [values.get(c) or "" for c in ARTICLE_BODY_COLUMNS])
    changes: dict[str, str] = {}
    masked = 0
    if decision != SENTENCES:
        log.append(f"{where} [{decision}] :: {title[:220]}")
        changes["title_sanitized"] = MASK_TITLE
        masked += 1
    for column in TEXT_COLUMNS:
        text = values.get(column)
        if not isinstance(text, str) or not text.strip():
            continue
        if decision == WHOLE:
            changes[column] = MASK_ARTICLE
            continue
        new_text, count = mask_sentences(text, log, f"{where} {column}")
        if count:
            changes[column] = new_text
            masked += count
    return decision, changes, masked


def clean_workbook(path: Path, log: list[str], write: bool) -> tuple[dict, int]:
    """Clean the press sheets; return per-section [(date, source, decision)] and the mask count."""
    workbook = load_workbook(path)
    decisions: dict[str, list[tuple[str, str, str]]] = {}
    total = 0
    for sheet in workbook.worksheets:
        columns = {cell.value: cell.column for cell in sheet[1] if cell.value}
        if "title_sanitized" not in columns:
            continue
        decisions[sheet.title] = []
        for row in range(2, sheet.max_row + 1):
            values = {name: sheet.cell(row=row, column=col).value for name, col in columns.items()}
            if not any(values.values()):
                continue
            where = f"{path.name} [{sheet.title}!r{row}]"
            decision, changes, masked = clean_row(values, log, where)
            decisions[sheet.title].append(
                (str(values.get("published_at")), str(values.get("media_source")), decision)
            )
            for name, new_value in changes.items():
                sheet.cell(row=row, column=columns[name]).value = new_value
            if masked and "redacted_odds_count" in columns:
                counter = sheet.cell(row=row, column=columns["redacted_odds_count"])
                counter.value = int(counter.value or 0) + masked
            total += masked
    if write and total:
        note_cleaning_in_metadata(workbook, total)
        workbook.save(path)
    return decisions, total


def note_cleaning_in_metadata(workbook, total: int) -> None:
    if "00_Metadonnees" not in workbook.sheetnames:
        return
    sheet = workbook["00_Metadonnees"]
    for row in range(1, sheet.max_row + 1):
        if sheet.cell(row=row, column=1).value == "warnings":
            previous = sheet.cell(row=row, column=2).value or ""
            cleaned_on = date.today().strftime("%d/%m/%Y")
            note = f"Nettoyage complémentaire {cleaned_on} : {total} masque(s) de pari."
            sheet.cell(row=row, column=2).value = f"{previous} {note}".strip()
            return


def clean_markdown(path: Path, decisions: dict, log: list[str], write: bool) -> int:
    output: list[str] = []
    masked, section, index, decision = 0, None, 0, SENTENCES
    for line in path.read_text(encoding="utf-8").split("\n"):
        section_match = MD_SECTION.match(line)
        if section_match or line.startswith("## "):
            section, index = (section_match.group(1) if section_match else None), 0
            decision = SENTENCES
            output.append(line)
            continue
        item = MD_ITEM.match(line)
        if item and section:
            date, source, decision = decisions[section][index]
            if (item.group(2), item.group(4).strip()) != (date, source.strip()):
                raise ValueError(f"{path.name} {section} item {index}: md/xlsx misaligned")
            index += 1
            if decision != SENTENCES:
                line = "".join(item.group(1, 2, 3, 4, 5)) + MASK_TITLE + item.group(7)
                masked += 1
            output.append(line)
            continue
        extract = MD_EXTRACT_PREFIX.match(line)
        if decision == WHOLE and section:
            if extract:
                output.append(extract.group(1) + MASK_ARTICLE)
            continue
        if not line.strip() or line.startswith("#") or not section:
            output.append(line)
            continue
        prefix, body = (extract.group(1), extract.group(2)) if extract else ("", line)
        new_body, count = mask_sentences(body, log, f"{path.name} [{section}]")
        output.append(prefix + new_body)
        masked += count
    if write and masked:
        path.write_text("\n".join(output), encoding="utf-8")
    return masked


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser()
    parser.add_argument("press_dir", type=Path)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    log: list[str] = []
    per_file: dict[str, int] = {}
    for xlsx_path in sorted(args.press_dir.glob("*.xlsx")):
        decisions, xlsx_count = clean_workbook(xlsx_path, log, write=not args.dry_run)
        md_path = xlsx_path.with_suffix(".md")
        md_count = clean_markdown(md_path, decisions, log, write=not args.dry_run)
        per_file[xlsx_path.name], per_file[md_path.name] = xlsx_count, md_count

    report = {"per_file": per_file, "passages": log}
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    touched = {name: count for name, count in per_file.items() if count}
    mode = "DRY RUN" if args.dry_run else "APPLIED"
    print(f"{mode}: {sum(touched.values())} masks in {len(touched)} files")
    for index, entry in enumerate(log):
        print(f"{index} {entry[:190]}")


if __name__ == "__main__":
    main()
