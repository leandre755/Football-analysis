"""Fonctions pures de calcul mathématique et tactique (xT, PSxG, progressivité, couloirs, postes."""

import math
from typing import Any

from .models import KARUN_SINGH_XT_GRID, POSITION_EXACT_MAP


def compute_xt_gain(
    start_x: float,
    start_y: float,
    end_x: float,
    end_y: float,
    pitch_length: float = 120.0,
    pitch_width: float = 80.0,
) -> float:
    """Calcule le gain positif d'Expected Threat (xT) sur la grille 12x8 de Karun Singh."""
    c1 = min(max(int((start_x / pitch_length) * 12), 0), 11)
    r1 = min(max(int((start_y / pitch_width) * 8), 0), 7)
    c2 = min(max(int((end_x / pitch_length) * 12), 0), 11)
    r2 = min(max(int((end_y / pitch_width) * 8), 0), 7)
    delta = KARUN_SINGH_XT_GRID[r2][c2] - KARUN_SINGH_XT_GRID[r1][c1]
    return max(0.0, delta)


def is_progressive_action(
    start_x: float,
    start_y: float,
    end_x: float,
    end_y: float,
    pitch_length: float = 120.0,
    pitch_width: float = 80.0,
) -> bool:
    """Vérifie si une passe ou conduite fait progresser le ballon d'au moins 10m ou entre dans l."""
    if start_x < 0.40 * pitch_length and end_x < 0.40 * pitch_length:
        return False

    goal_x, goal_y = pitch_length, pitch_width / 2.0
    dist_start = math.hypot(goal_x - start_x, goal_y - start_y)
    dist_end = math.hypot(goal_x - end_x, goal_y - end_y)
    threshold = 10.0 * (pitch_length / 105.0)

    in_box_start = (start_x >= (102.0 / 120.0) * pitch_length) and (
        (18.0 / 80.0) * pitch_width <= start_y <= (62.0 / 80.0) * pitch_width
    )
    in_box_end = (end_x >= (102.0 / 120.0) * pitch_length) and (
        (18.0 / 80.0) * pitch_width <= end_y <= (62.0 / 80.0) * pitch_width
    )
    return ((dist_start - dist_end) >= threshold) or (not in_box_start and in_box_end)


def estimate_psxg_from_shot(shot_obj: dict[str, Any], is_on_target: bool) -> float | None:
    """Extrait ou calcule le PSxG/xGOT uniquement sur tir cadré (0.0 si non cadré, None si absen."""
    if "xgot" in shot_obj and shot_obj["xgot"] is not None:
        return round(float(shot_obj["xgot"]), 4)
    if not is_on_target:
        return 0.0
    if "statsbomb_xg" not in shot_obj or shot_obj["statsbomb_xg"] is None:
        return None

    base_xg = float(shot_obj["statsbomb_xg"])
    end_loc = shot_obj.get("end_location", [])
    if len(end_loc) >= 3:
        _, goal_y, goal_z = float(end_loc[0]), float(end_loc[1]), float(end_loc[2])
        dist_from_center_y = abs(goal_y - 40.0) / 4.0
        height_factor = min(max(goal_z / 2.67, 0.0), 1.0)
        placement_mult = 0.85 + 0.55 * max(dist_from_center_y, 0.7 * height_factor)
        return min(0.99, round(base_xg * placement_mult, 4))
    return None


def classify_corridor(y_coord: float, pitch_width: float = 80.0) -> str:
    """Découpe la largeur du terrain en 3 couloirs tactiques : Gauche, Axe, Droite."""
    ratio = y_coord / pitch_width
    if ratio < (26.67 / 80.0):
        return "Gauche"
    if ratio <= (53.33 / 80.0):
        return "Axe"
    return "Droite"


def resolve_exact_position(raw_pos: str, formation: str | int | None = None) -> str:
    """
    Traduit le poste tactique en distinguant strictement 'ailier', 'piston' et 'latéral'.
    Dans une défense à 3 centraux (ex: 3-5-2, 3-4-3, 5-3-2), les latéraux deviennent pistons.
    """
    mapped = POSITION_EXACT_MAP.get(raw_pos.strip(), raw_pos.strip().lower() or "joueur de champ")
    fmt_str = str(formation or "").replace("-", "").strip()
    is_back_three = fmt_str.startswith(("3", "5"))
    if is_back_three and mapped == "latéral droit":
        return "piston droit"
    if is_back_three and mapped == "latéral gauche":
        return "piston gauche"
    return mapped


def safe_ratio_pct(numerator: int | float, denominator: int | float) -> float | None:
    """Retourne un pourcentage arrondi ou None si le dénominateur est nul (zéro valeur inventée)."""
    if denominator <= 0:
        return None
    return round((float(numerator) / float(denominator)) * 100.0, 1)


def safe_mean(values: list[float | int | None], digits: int = 2) -> float | None:
    """Calcule la moyenne des valeurs non-None ou retourne None si aucune donnée valide."""
    valid = [float(v) for v in values if v is not None]
    if not valid:
        return None
    return round(sum(valid) / len(valid), digits)
