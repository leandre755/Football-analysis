"""Calibrated MatchIndexEngine (55% venue / 32% season / 13% form 6m, zero double-counting)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TeamStats:
    """Statistiques complètes d'une équipe (Total, Domicile/Extérieur, et Forme 6 matchs)."""

    name: str
    league: str
    all_p: int
    all_gf: int
    all_ga: int
    all_pts: int
    home_p: int
    home_gf: int
    home_ga: int
    home_pts: int
    away_p: int
    away_gf: int
    away_ga: int
    away_pts: int
    form_p: int
    form_gf: int
    form_ga: int
    form_pts: int
    form_str: str = ""


@dataclass
class MatchPrediction:
    """Résultat complet généré par le moteur d'index prédictif."""

    home_team: str
    away_team: str
    league: str
    is_valid: bool
    power_home: float
    power_away: float
    form_diff: float
    expected_goals_home: float
    expected_goals_away: float
    expected_goal_diff: float
    index: float
    prob_home: int
    prob_draw: int
    prob_away: int
    predicted_score_home: int
    predicted_score_away: int
    tip: str
    tip_color: str
    value_bet: str | None = None
    value_edge: float | None = None


class MatchIndexEngine:
    """Moteur calibré (55% Terrain / 32% Saison / 13% Forme 6M) sans double comptage."""

    def __init__(
        self,
        weight_venue: float = 0.55,
        weight_overall: float = 0.32,
        weight_form: float = 0.13,
        home_advantage_goals: float = 0.0,
        pts_bonus_weight: float = 0.0,
    ) -> None:
        self.weight_venue = weight_venue
        self.weight_overall = weight_overall
        self.weight_form = weight_form
        self.home_advantage_goals = home_advantage_goals
        self.pts_bonus_weight = pts_bonus_weight

    @staticmethod
    def index_to_probabilities(index: float) -> tuple[int, int, int]:
        """Convertit l'INDEX en probabilités 1 / X / 2 via projection cubique normalisée."""
        x = max(-6.5, min(6.5, index))
        p1_raw = -0.1106 * (x**3) + 0.4768 * (x**2) + 11.3845 * x + 35.9907
        px_raw = -0.0175 * (x**3) - 0.9314 * (x**2) - 0.1838 * x + 27.1726
        p2_raw = 0.1281 * (x**3) + 0.4546 * (x**2) - 11.2006 * x + 36.8367

        p1_clamped = max(2.0, min(92.0, p1_raw))
        px_clamped = max(5.0, min(33.0, px_raw))
        p2_clamped = max(2.0, min(92.0, p2_raw))

        total = p1_clamped + px_clamped + p2_clamped
        p1 = int(round(p1_clamped * 100.0 / total))
        p2 = int(round(p2_clamped * 100.0 / total))
        px = 100 - p1 - p2
        return p1, px, p2

    @staticmethod
    def classify_tip(index: float) -> tuple[str, str]:
        """Classe l'orientation pure selon les seuils d'INDEX."""
        if index >= 1.00:
            return "1", "DARK_GREEN"
        if index >= 0.00:
            return "1X", "LIGHT_GREEN"
        if index > -1.00:
            return "X2", "LIGHT_RED"
        return "2", "DARK_RED"

    def compute_prediction(
        self,
        home: TeamStats,
        away: TeamStats,
        odds: tuple[float, float, float] | None = None,
    ) -> MatchPrediction:
        """Calcule Power Home/Away, Form Diff, Buts Attendus, INDEX et 1/X/2."""
        is_valid = home.all_p >= 6 and away.all_p >= 6 and home.home_p >= 3 and away.away_p >= 3

        h_gf_v = home.home_gf / max(1, home.home_p)
        h_ga_v = home.home_ga / max(1, home.home_p)
        h_pts_v = home.home_pts / max(1, home.home_p)
        a_gf_v = away.away_gf / max(1, away.away_p)
        a_ga_v = away.away_ga / max(1, away.away_p)
        a_pts_v = away.away_pts / max(1, away.away_p)

        h_gf_f = home.form_gf / max(1, home.form_p)
        h_ga_f = home.form_ga / max(1, home.form_p)
        h_pts_f = home.form_pts / max(1, home.form_p)
        a_gf_f = away.form_gf / max(1, away.form_p)
        a_ga_f = away.form_ga / max(1, away.form_p)
        a_pts_f = away.form_pts / max(1, away.form_p)

        h_gf_a = home.all_gf / max(1, home.all_p)
        h_ga_a = home.all_ga / max(1, home.all_p)
        h_pts_a = home.all_pts / max(1, home.all_p)
        a_gf_a = away.all_gf / max(1, away.all_p)
        a_ga_a = away.all_ga / max(1, away.all_p)
        a_pts_a = away.all_pts / max(1, away.all_p)

        eg_h_v, eg_a_v = (h_gf_v + a_ga_v) / 2.0, (a_gf_v + h_ga_v) / 2.0
        eg_h_f, eg_a_f = (h_gf_f + a_ga_f) / 2.0, (a_gf_f + h_ga_f) / 2.0
        eg_h_a, eg_a_a = (h_gf_a + a_ga_a) / 2.0, (a_gf_a + h_ga_a) / 2.0

        power_home = round(2.0 * (eg_h_v - eg_a_v), 2)
        power_away = round(2.0 * (eg_a_v - eg_h_v), 2)
        form_diff = round(2.0 * (eg_h_f - eg_a_f), 2)

        comb_pts = (
            self.weight_venue * ((h_pts_v - a_pts_v) / 3.0)
            + self.weight_overall * ((h_pts_a - a_pts_a) / 3.0)
            + self.weight_form * ((h_pts_f - a_pts_f) / 3.0)
        )
        g_h = max(
            0.35,
            self.weight_venue * eg_h_v
            + self.weight_overall * eg_h_a
            + self.weight_form * eg_h_f
            + self.home_advantage_goals * 0.5
            + self.pts_bonus_weight * max(0.0, comb_pts),
        )
        g_a = max(
            0.30,
            self.weight_venue * eg_a_v
            + self.weight_overall * eg_a_a
            + self.weight_form * eg_a_f
            - self.home_advantage_goals * 0.25
            + self.pts_bonus_weight * max(0.0, -comb_pts),
        )

        expected_diff = g_h - g_a
        index = round(2.0 * expected_diff, 2)
        p1, px, p2 = self.index_to_probabilities(index)
        tip, tip_color = self.classify_tip(index)
        score_h, score_a = _exact_score(index, g_h + g_a)

        value_bet: str | None = None
        value_edge: float | None = None
        if odds is not None:
            o1, ox, o2 = odds
            edges = [("1", (p1 / 100.0) * o1 - 1.0), ("X", (px / 100.0) * ox - 1.0)]
            edges.append(("2", (p2 / 100.0) * o2 - 1.0))
            best_out, best_edge = max(edges, key=lambda item: item[1])
            if best_edge > 0.04:
                value_bet = best_out
                value_edge = round(best_edge * 100.0, 1)

        return MatchPrediction(
            home_team=home.name,
            away_team=away.name,
            league=home.league,
            is_valid=is_valid,
            power_home=power_home,
            power_away=power_away,
            form_diff=form_diff,
            expected_goals_home=round(g_h, 2),
            expected_goals_away=round(g_a, 2),
            expected_goal_diff=round(expected_diff, 2),
            index=index,
            prob_home=p1,
            prob_draw=px,
            prob_away=p2,
            predicted_score_home=score_h,
            predicted_score_away=score_a,
            tip=tip,
            tip_color=tip_color,
            value_bet=value_bet,
            value_edge=value_edge,
        )


def _exact_score(index: float, total_goals: float) -> tuple[int, int]:
    if abs(index) < 0.45:
        base = 2 if total_goals >= 3.35 else 1
        return base, base
    margin = max(1, int(round(abs(index) / 2.0)))
    if margin == 1:
        hi, lo = (3, 2) if total_goals >= 3.8 else ((1, 0) if total_goals < 2.15 else (2, 1))
    elif margin == 2:
        hi, lo = (3, 1) if total_goals >= 3.0 else (2, 0)
    else:
        hi, lo = (4, 1) if total_goals >= 4.0 else (3, 0)
    return (hi, lo) if index >= 0.45 else (lo, hi)
