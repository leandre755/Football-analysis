"""Transfermarkt collector for club squads/injuries and player contracts/injuries."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Literal
from urllib.parse import quote_plus

from scrapling.parser import Selector

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.core.models import (
    CollectorStatus,
    SheetSpec,
    WorkbookReport,
    utc_now_iso,
)

_BASE = "https://www.transfermarkt.fr"
_CLUB_HREF_RE = re.compile(r"^/([^/]+)/startseite/verein/(\d+)$")
_PLAYER_HREF_RE = re.compile(r"^/([^/]+)/profil/spieler/(\d+)$")
_SQUAD_COLS = [
    "numero",
    "joueur",
    "poste",
    "naissance_age",
    "taille",
    "pied",
    "arrivee",
    "fin_contrat",
    "valeur_marchande",
]
_CLUB_INJ_COLS = ["joueur", "poste", "age", "raison", "depuis", "retour_prevu", "matchs_manques"]
_PLAYER_INJ_COLS = ["saison", "blessure", "debut", "fin", "jours", "matchs_manques"]


def _clean_text(nodes: list[str]) -> str | None:
    txt = " ".join(" ".join(nodes).replace("\xa0", " ").split())
    return txt if txt and txt != "-" else None


def _score_tm_candidate(slug: str, query: str) -> int:
    q_low = query.lower()
    s_low = slug.lower()
    score = sum(20 for tok in re.split(r"\W+", q_low) if len(tok) >= 2 and tok in s_low)
    if any(b in s_low for b in ("-b-", "-ii-", "-u19", "-u21", "-u23", "-jugend", "-fem")):
        if not any(b.strip("-") in q_low for b in ("u19", "u21", "u23", "fem")):
            score -= 35
    if s_low.endswith("-b") or s_low.endswith("-ii"):
        score -= 35
    return score


def _resolve_tm_entity(
    query: str,
    entity_type: str,
) -> tuple[str | None, str | None, CollectorStatus | None]:
    search_url = f"{_BASE}/schnellsuche/ergebnis/schnellsuche?query={quote_plus(query)}"
    out = fetch_url(search_url)
    if out.status_code != 200:
        return None, None, out.gate or "NOT_FOUND"
    sel = out.as_selector()
    pattern = _CLUB_HREF_RE if entity_type == "team" else _PLAYER_HREF_RE
    candidates: list[tuple[int, str, str]] = []
    for href in sel.css("a::attr(href)").getall():
        m = pattern.match(href.strip())
        if m:
            slug, ent_id = m.groups()
            candidates.append((_score_tm_candidate(slug, query), slug, ent_id))
    if not candidates:
        return None, None, "NOT_FOUND"
    candidates.sort(key=lambda item: item[0], reverse=True)
    _, best_slug, best_id = candidates[0]
    return best_slug, best_id, None


def _parse_club_squad_rows(sel: Selector) -> list[list[Any]]:
    rows: list[list[Any]] = []
    for tr in sel.css("table.items > tbody > tr"):
        tds = tr.css("td")
        if len(tds) < 13:
            continue
        c = [_clean_text(td.css("::text").getall()) for td in tds]
        rows.append([c[0], c[3], c[4], c[5], c[7], c[8], c[9], c[11], c[12]])
    return rows


def _parse_club_injury_rows(sel: Selector) -> list[list[Any]]:
    rows: list[list[Any]] = []
    for tr in sel.css("table.items > tbody > tr"):
        tds = tr.css("td")
        if len(tds) < 9:
            continue
        c = [_clean_text(td.css("::text").getall()) for td in tds]
        rows.append([c[2], c[3], c[4], c[5], c[6], c[7], c[8]])
    return rows


def _parse_player_profile(sel: Selector) -> list[list[Any]]:
    full_name = _clean_text(sel.css("h1::text").getall())
    mv = _clean_text(sel.css("a.data-header__market-value-wrapper::text").getall())
    rows: list[list[Any]] = [["Nom", full_name], ["Valeur marchande", mv]]
    for lbl, val in zip(
        sel.css("span.info-table__content--regular"),
        sel.css("span.info-table__content--bold"),
        strict=False,
    ):
        k = _clean_text(lbl.css("::text").getall())
        v = _clean_text(val.css("::text").getall())
        if k:
            rows.append([k.rstrip(":"), v])
    return rows


def _parse_player_injuries(sel: Selector) -> list[list[Any]]:
    rows: list[list[Any]] = []
    for tr in sel.css("table.items > tbody > tr"):
        tds = tr.css("td")
        if len(tds) >= 6:
            rows.append([_clean_text(td.css("::text").getall()) for td in tds[:6]])
    return rows


def _build_sheets_from_selectors(
    entity_type: str,
    primary_sel: Selector,
    injuries_sel: Selector | None = None,
) -> list[SheetSpec]:
    inj_s = injuries_sel if injuries_sel is not None else Selector("")
    if entity_type == "team":
        return [
            SheetSpec(
                name="Effectif_Contrats",
                columns=_SQUAD_COLS,
                rows=_parse_club_squad_rows(primary_sel),
            ),
            SheetSpec(
                name="Absents_Actuels",
                columns=_CLUB_INJ_COLS,
                rows=_parse_club_injury_rows(inj_s),
            ),
        ]
    return [
        SheetSpec(
            name="Profil_Contrat",
            columns=["Champ", "Valeur"],
            rows=_parse_player_profile(primary_sel),
        ),
        SheetSpec(
            name="Historique_Blessures",
            columns=_PLAYER_INJ_COLS,
            rows=_parse_player_injuries(inj_s),
        ),
    ]


def scrape_transfermarkt(
    query: str,
    *,
    entity_type: Literal["team", "player"] = "team",
    out_path: str | Path,
    local_file: str | Path | None = None,
) -> WorkbookReport:
    """Resolve team or player on Transfermarkt and export squad/contracts/injuries."""
    if local_file is not None:
        html = Path(local_file).read_text(encoding="utf-8", errors="replace")
        low = html.lower()
        is_injury_page = "kader" not in low and any(
            k in low for k in ("sperrenundverletzungen", "/verletzungen/", "matchs manqu")
        )
        p_sel = Selector("") if is_injury_page else Selector(html)
        i_sel = Selector(html) if is_injury_page else Selector("")
        sheets = _build_sheets_from_selectors(entity_type, p_sel, i_sel)
        report = WorkbookReport(
            source="Transfermarkt",
            query=query,
            entity_type=entity_type,
            status="LOCAL_IMPORT" if any(s.rows for s in sheets) else "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=str(local_file),
            collection_mode="LOCAL_FILE",
            sheets=sheets,
        )
        write_workbook_report(report, out_path)
        return report

    slug, ent_id, err_status = _resolve_tm_entity(query, entity_type)
    if err_status or not slug or not ent_id:
        report = WorkbookReport(
            source="Transfermarkt",
            query=query,
            entity_type=entity_type,
            status=err_status or "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=f"{_BASE}/schnellsuche/ergebnis/schnellsuche?query={quote_plus(query)}",
            collection_mode="LIVE",
            warnings=["Entité introuvable sur Transfermarkt."],
        )
        write_workbook_report(report, out_path)
        return report

    if entity_type == "team":
        primary_url = f"{_BASE}/{slug}/kader/verein/{ent_id}/plus/1"
        inj_url = f"{_BASE}/{slug}/sperrenundverletzungen/verein/{ent_id}"
    else:
        primary_url = f"{_BASE}/{slug}/profil/spieler/{ent_id}"
        inj_url = f"{_BASE}/{slug}/verletzungen/spieler/{ent_id}"

    p_out = fetch_url(primary_url)
    i_out = fetch_url(inj_url)
    p_sel = p_out.as_selector() if p_out.status_code == 200 else Selector("")
    i_sel = i_out.as_selector() if i_out.status_code == 200 else Selector("")
    sheets = _build_sheets_from_selectors(entity_type, p_sel, i_sel)

    report = WorkbookReport(
        source="Transfermarkt",
        query=query,
        entity_type=entity_type,
        status="OK" if any(s.rows for s in sheets) else "NOT_FOUND",
        fetched_at_utc=utc_now_iso(),
        provenance_url=primary_url,
        collection_mode="LIVE",
        sheets=sheets,
    )
    write_workbook_report(report, out_path)
    return report
