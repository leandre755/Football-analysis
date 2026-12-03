"""Exportateurs Excel (.xlsx) et Markdown (.md) générant les 5 onglets obligatoires."""

import pathlib
from typing import Any

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.utils.cell import range_boundaries

from .models import AnalyticsDataset

NAVY_HEADER, TEAL_SUB, ZEBRA_FILL, BORDER_GRAY = "1B365D", "2C6B74", "F4F7FA", "CBD5E1"
ColSpec = tuple[str, str, bool]

COLS_MATCHS_EQUIPE: list[ColSpec] = [
    ("match_id", "0", True),
    ("date_utc", "", False),
    ("competition", "", False),
    ("domicile_exterieur", "", False),
    ("adversaire", "", False),
    ("rang_adversaire", "#,##0", True),
    ("score_mt", "", False),
    ("score_fin", "", False),
    ("buts_jeu_courant", "#,##0", True),
    ("buts_cpa", "#,##0", True),
    ("buts_penalty", "#,##0", True),
    ("cartons_rouges", "#,##0", True),
    ("xG", "0.00", True),
    ("xGA", "0.00", True),
    ("npxG", "0.00", True),
    ("PPDA", "0.00", True),
    ("Field_Tilt_%", "0.0", True),
    ("xT", "0.00", True),
    ("passes_progressives", "#,##0", True),
    ("SCA", "#,##0", True),
    ("GCA", "#,##0", True),
    ("duels_aeriens_%", "0.0", True),
    ("provenance", "", False),
]

COLS_JOUEURS: list[ColSpec] = [
    ("match_id", "0", True),
    ("date_utc", "", False),
    ("competition", "", False),
    ("equipe", "", False),
    ("joueur", "", False),
    ("titulaire_ou_banc", "", False),
    ("minutes", "#,##0", True),
    ("poste_exact", "", False),
    ("xG", "0.000", True),
    ("npxG", "0.000", True),
    ("PSxG_xGOT", "0.000", True),
    ("buts", "#,##0", True),
    ("xA", "0.000", True),
    ("xAG", "0.000", True),
    ("passes_decisives", "#,##0", True),
    ("key_passes", "#,##0", True),
    ("SCA", "#,##0", True),
    ("GCA", "#,##0", True),
    ("xT", "0.000", True),
    ("passes_progressives", "#,##0", True),
    ("courses_progressives", "#,##0", True),
    ("xGChain", "0.000", True),
    ("xGBuildup", "0.000", True),
    ("tacles_interceptions", "#,##0", True),
    ("recuperations", "#,##0", True),
    ("duels_aeriens_%", "0.0", True),
    ("fautes_commises", "#,##0", True),
    ("fautes_subies", "#,##0", True),
    ("cartons_jaunes", "#,##0", True),
    ("cartons_rouges", "#,##0", True),
]

COLS_GARDIENS: list[ColSpec] = [
    ("match_id", "0", True),
    ("date_utc", "", False),
    ("equipe", "", False),
    ("gardien", "", False),
    ("minutes", "#,##0", True),
    ("PSxG_plus_minus", "+0.000;-0.000;0.000", True),
    ("crosses_stopped_%", "0.0", True),
    ("OPA", "#,##0", True),
]

COLS_COULOIRS: list[ColSpec] = [
    ("match_id", "0", True),
    ("date_utc", "", False),
    ("competition", "", False),
    ("equipe", "", False),
    ("adversaire", "", False),
    ("couloir", "", False),
    ("pct_attaques", "0.0", True),
    ("xT_genere", "0.000", True),
    ("xT_concede", "0.000", True),
    ("passes_progressives", "#,##0", True),
    ("centres", "#,##0", True),
]

COLS_IMPACT: list[ColSpec] = [
    ("competition", "", False),
    ("equipe", "", False),
    ("joueur_cible", "", False),
    ("condition", "", False),
    ("nb_matchs", "#,##0", True),
    ("points/match", "0.00", True),
    ("npxG", "0.00", True),
    ("xGA", "0.00", True),
    ("xT_Gauche", "0.000", True),
    ("xT_Axe", "0.000", True),
    ("xT_Droite", "0.000", True),
    ("SCA", "0.0", True),
    ("Field_Tilt_%", "0.0", True),
    ("PPDA", "0.00", True),
]


def _style_merged(ws: Any, cell_range: str, font: Font, fill: PatternFill) -> None:
    min_c, min_r, max_c, max_r = range_boundaries(cell_range)
    align = Alignment(horizontal="left", vertical="center")
    for row in ws.iter_rows(min_row=min_r, max_row=max_r, min_col=min_c, max_col=max_c):
        for cell in row:
            cell.font, cell.fill, cell.alignment = font, fill, align


def _write_sheet_table(
    ws: Any,
    title: str,
    subtitle: str,
    columns: list[ColSpec],
    rows: list[tuple[Any, ...]],
) -> None:
    """Écrit un onglet Excel sans aucune ligne de somme de grandeurs incompatibles."""
    ws.views.sheetView[0].showGridLines = True
    ws.freeze_panes = "A5"
    last_col = get_column_letter(max(len(columns), 3))
    f_title = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
    f_sub = Font(name="Calibri", size=10, italic=True, color="FFFFFF")
    f_th = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    f_td = Font(name="Calibri", size=10, bold=False, color="1E293B")
    bg_title = PatternFill(start_color=NAVY_HEADER, end_color=NAVY_HEADER, fill_type="solid")
    bg_sub = PatternFill(start_color=TEAL_SUB, end_color=TEAL_SUB, fill_type="solid")
    bg_zebra = PatternFill(start_color=ZEBRA_FILL, end_color=ZEBRA_FILL, fill_type="solid")
    bdr = Border(
        left=Side(style="thin", color=BORDER_GRAY),
        right=Side(style="thin", color=BORDER_GRAY),
        top=Side(style="thin", color=BORDER_GRAY),
        bottom=Side(style="thin", color=BORDER_GRAY),
    )

    banners = ((1, title, f_title, bg_title, 26), (2, subtitle, f_sub, bg_sub, 19))
    for r_n, txt, fnt, bg, h_px in banners:
        ws.merge_cells(f"A{r_n}:{last_col}{r_n}")
        ws[f"A{r_n}"] = txt
        _style_merged(ws, f"A{r_n}:{last_col}{r_n}", fnt, bg)
        ws.row_dimensions[r_n].height = h_px

    for c_idx, (h_label, _, _) in enumerate(columns, start=1):
        c = ws.cell(row=4, column=c_idx, value=h_label)
        c.font, c.fill, c.border = f_th, bg_title, bdr
        c.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[4].height = 23

    for r_idx, row_vals in enumerate(rows, start=5):
        for c_idx, val in enumerate(row_vals, start=1):
            _, num_fmt, is_num = columns[c_idx - 1]
            cell = ws.cell(row=r_idx, column=c_idx, value=val)
            cell.font, cell.border = f_td, bdr
            if r_idx % 2 == 0:
                cell.fill = bg_zebra
            align_h = "right" if is_num else "left"
            cell.alignment = Alignment(horizontal=align_h, vertical="center")
            if val is not None and is_num and num_fmt:
                cell.number_format = num_fmt

    for c_idx in range(1, len(columns) + 1):
        col_let = get_column_letter(c_idx)
        max_l = len(columns[c_idx - 1][0])
        for r_idx in range(5, len(rows) + 5):
            v = ws.cell(row=r_idx, column=c_idx).value
            if v is not None:
                max_l = max(max_l, len(str(v)))
        ws.column_dimensions[col_let].width = min(max(max_l + 4, 12), 36)
    ws.page_setup.orientation = "landscape"
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def _mid(v: str) -> int | str:
    return int(v) if v.isdigit() else v


def _extract_5_table_tuples(ds: AnalyticsDataset) -> tuple[list[tuple[Any, ...]], ...]:
    """Convertit les 5 listes de dataclasses en tuples ordonnés pour Excel et Markdown."""
    r1 = [
        (
            _mid(r.match_id),
            r.date_utc,
            r.competition,
            f"{r.equipe} ({r.domicile_exterieur})",
            r.adversaire,
            r.rang_adversaire,
            r.score_mt,
            r.score_fin,
            r.buts_jeu_courant,
            r.buts_cpa,
            r.buts_penalty,
            r.cartons_rouges,
            r.xg,
            r.xga,
            r.npxg,
            r.ppda,
            r.field_tilt_pct,
            r.xt,
            r.passes_progressives,
            r.sca,
            r.gca,
            r.duels_aeriens_pct,
            r.provenance,
        )
        for r in ds.team_matches
    ]
    r2 = [
        (
            _mid(r.match_id),
            r.date_utc,
            r.competition,
            r.equipe,
            r.joueur,
            r.titulaire_ou_banc,
            r.minutes,
            r.poste_exact,
            r.xg,
            r.npxg,
            r.psxg_xgot,
            r.buts,
            r.xa,
            r.xag,
            r.passes_decisives,
            r.key_passes,
            r.sca,
            r.gca,
            r.xt,
            r.passes_progressives,
            r.courses_progressives,
            r.xg_chain,
            r.xg_buildup,
            r.tacles_interceptions,
            r.recuperations,
            r.duels_aeriens_pct,
            r.fautes_commises,
            r.fautes_subies,
            r.cartons_jaunes,
            r.cartons_rouges,
        )
        for r in ds.player_matches
    ]
    r3 = [
        (
            _mid(r.match_id),
            r.date_utc,
            r.equipe,
            r.gardien,
            r.minutes,
            r.psxg_plus_minus,
            r.crosses_stopped_pct,
            r.opa,
        )
        for r in ds.gk_matches
    ]
    r4 = [
        (
            _mid(r.match_id),
            r.date_utc,
            r.competition,
            r.equipe,
            r.adversaire,
            r.couloir,
            r.pct_attaques,
            r.xt_genere,
            r.xt_concede,
            r.passes_progressives,
            r.centres,
        )
        for r in ds.corridors
    ]
    r5 = [
        (
            r.competition,
            r.equipe,
            r.joueur_cible,
            r.condition,
            r.nb_matchs,
            r.points_par_match,
            r.npxg,
            r.xga,
            r.xt_gauche,
            r.xt_axe,
            r.xt_droite,
            r.sca,
            r.field_tilt_pct,
            r.ppda,
        )
        for r in ds.impacts
    ]
    return r1, r2, r3, r4, r5


def export_dataset_to_excel(dataset: AnalyticsDataset, output_xlsx_path: pathlib.Path) -> None:
    """Génère le classeur Excel (.xlsx) avec exactement les 5 onglets obligatoires."""
    wb = openpyxl.Workbook()
    r1, r2, r3, r4, r5 = _extract_5_table_tuples(dataset)
    specs = [
        (wb.active, "Matchs_Equipe", f"1. MATCHS_EQUIPE — {dataset.title}", COLS_MATCHS_EQUIPE, r1),
        (wb.create_sheet(), "Joueurs_Par_Match", "2. JOUEURS_PAR_MATCH", COLS_JOUEURS, r2),
        (wb.create_sheet(), "Gardiens_Par_Match", "3. GARDIENS_PAR_MATCH", COLS_GARDIENS, r3),
        (wb.create_sheet(), "Couloirs_Match", "4. COULOIRS_MATCH", COLS_COULOIRS, r4),
        (wb.create_sheet(), "Impact_Absences", "5. IMPACT_ABSENCES", COLS_IMPACT, r5),
    ]
    for ws, s_name, banner, cols, rows in specs:
        ws.title = s_name
        _write_sheet_table(ws, banner, dataset.subtitle, cols, rows)
    output_xlsx_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(output_xlsx_path))


def _render_md_table(columns: list[ColSpec], rows: list[tuple[Any, ...]]) -> list[str]:
    headers = "| " + " | ".join(c[0] for c in columns) + " |"
    sep = "| " + " | ".join("---:" if c[2] else ":---" for c in columns) + " |"
    out = [headers, sep]
    for row in rows[:65]:
        cells: list[str] = []
        for idx, val in enumerate(row):
            _, fmt, _ = columns[idx]
            if val is None:
                cells.append("null")
            elif isinstance(val, float) and "0." in fmt:
                d = 3 if "000" in fmt else (2 if "00" in fmt else 1)
                cells.append(f"{val:.{d}f}")
            else:
                cells.append(str(val))
        out.append("| " + " | ".join(cells) + " |")
    return out


def export_dataset_to_markdown(dataset: AnalyticsDataset, output_md_path: pathlib.Path) -> None:
    """Génère le rapport Markdown (.md) contenant exactement les 5 sections correspondantes."""
    r1, r2, r3, r4, r5 = _extract_5_table_tuples(dataset)
    guarantees = (
        "**Garanties Architecturales :** Zéro valeur inventée (`null` strict), "
        "séparation Double-Aveugle (zéro cote bookmaker), mur temporel `--before` strict, "
        "et zéro addition de grandeurs incompatibles."
    )
    lines: list[str] = [
        f"# {dataset.title}",
        "",
        f"**Mode CLI :** `{dataset.mode}` | **Paramètres :** {dataset.subtitle}  ",
        guarantees,
        "## 1. Onglet `Matchs_Equipe`",
        *_render_md_table(COLS_MATCHS_EQUIPE, r1),
        "## 2. Onglet `Joueurs_Par_Match`",
        *_render_md_table(COLS_JOUEURS, r2),
        "## 3. Onglet `Gardiens_Par_Match`",
        *_render_md_table(COLS_GARDIENS, r3),
        "## 4. Onglet `Couloirs_Match`",
        *_render_md_table(COLS_COULOIRS, r4),
        "## 5. Onglet `Impact_Absences`",
        *_render_md_table(COLS_IMPACT, r5),
    ]
    output_md_path.parent.mkdir(parents=True, exist_ok=True)
    output_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
