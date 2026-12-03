"""Modèles de données typés (Python 3.12+) pour l'analyse tactique de football."""

from dataclasses import dataclass
from typing import Any

# Grille officielle Expected Threat (xT) de Karun Singh (12 colonnes x 8 lignes)
KARUN_SINGH_XT_GRID: tuple[tuple[float, ...], ...] = (
    (
        0.00638303,
        0.00779616,
        0.00844854,
        0.00977659,
        0.01126267,
        0.01248344,
        0.01473596,
        0.01745060,
        0.02122129,
        0.02756312,
        0.03485072,
        0.03792590,
    ),
    (
        0.00750072,
        0.00878589,
        0.00942382,
        0.01059490,
        0.01214719,
        0.01384540,
        0.01611813,
        0.01870347,
        0.02401521,
        0.02953272,
        0.04066992,
        0.04647721,
    ),
    (
        0.00887990,
        0.00977745,
        0.01001304,
        0.01110462,
        0.01269174,
        0.01429128,
        0.01685596,
        0.01935132,
        0.02412240,
        0.02855202,
        0.05491138,
        0.06442595,
    ),
    (
        0.00941056,
        0.01082722,
        0.01016549,
        0.01132376,
        0.01262646,
        0.01484598,
        0.01689528,
        0.01997070,
        0.02385149,
        0.03511326,
        0.10805102,
        0.25745362,
    ),
    (
        0.00941056,
        0.01082722,
        0.01016549,
        0.01132376,
        0.01262646,
        0.01484598,
        0.01689528,
        0.01997070,
        0.02385149,
        0.03511326,
        0.10805102,
        0.25745362,
    ),
    (
        0.00887990,
        0.00977745,
        0.01001304,
        0.01110462,
        0.01269174,
        0.01429128,
        0.01685596,
        0.01935132,
        0.02412240,
        0.02855202,
        0.05491138,
        0.06442595,
    ),
    (
        0.00750072,
        0.00878589,
        0.00942382,
        0.01059490,
        0.01214719,
        0.01384540,
        0.01611813,
        0.01870347,
        0.02401521,
        0.02953272,
        0.04066992,
        0.04647721,
    ),
    (
        0.00638303,
        0.00779616,
        0.00844854,
        0.00977659,
        0.01126267,
        0.01248344,
        0.01473596,
        0.01745060,
        0.02122129,
        0.02756312,
        0.03485072,
        0.03792590,
    ),
)

COMPETITION_REGISTRY: dict[str, list[tuple[int, int, str]]] = {
    "FIFA World Cup": [(43, 106, "FIFA World Cup 2022"), (43, 3, "FIFA World Cup 2018")],
    "Copa America": [(223, 282, "Copa America 2024")],
    "UEFA Euro": [(55, 282, "UEFA Euro 2024"), (55, 43, "UEFA Euro 2020")],
    "La Liga": [(11, 90, "La Liga 2020/2021")],
}

POSITION_EXACT_MAP: dict[str, str] = {
    "Goalkeeper": "gardien",
    "Right Back": "latéral droit",
    "Left Back": "latéral gauche",
    "Right Wing Back": "piston droit",
    "Left Wing Back": "piston gauche",
    "Right Wing": "ailier droit",
    "Left Wing": "ailier gauche",
    "Right Center Back": "défenseur central",
    "Left Center Back": "défenseur central",
    "Center Back": "défenseur central",
    "Center Defensive Midfield": "milieu défensif",
    "Right Defensive Midfield": "milieu défensif",
    "Left Defensive Midfield": "milieu défensif",
    "Right Center Midfield": "milieu relayeur",
    "Left Center Midfield": "milieu relayeur",
    "Center Midfield": "milieu central",
    "Right Midfield": "ailier droit",
    "Left Midfield": "ailier gauche",
    "Center Attacking Midfield": "milieu offensif",
    "Right Attacking Midfield": "ailier droit",
    "Left Attacking Midfield": "ailier gauche",
    "Center Forward": "avant-centre",
    "Right Center Forward": "avant-centre",
    "Left Center Forward": "avant-centre",
    "Secondary Striker": "second attaquant",
}


@dataclass(slots=True)
class TeamMatchRow:
    """Onglet 1 : Matchs_Equipe."""

    match_id: str
    date_utc: str
    competition: str
    equipe: str
    domicile_exterieur: str
    adversaire: str
    rang_adversaire: int | None
    score_mt: str | None
    score_fin: str | None
    points_match: float | None
    buts_jeu_courant: int | None
    buts_cpa: int | None
    buts_penalty: int | None
    cartons_rouges: int | None
    xg: float | None
    xga: float | None
    npxg: float | None
    ppda: float | None
    field_tilt_pct: float | None
    xt: float | None
    passes_progressives: int | None
    sca: int | None
    gca: int | None
    duels_aeriens_pct: float | None
    provenance: str


@dataclass(slots=True)
class PlayerMatchRow:
    """Onglet 2 : Joueurs_Par_Match."""

    match_id: str
    date_utc: str
    competition: str
    equipe: str
    joueur: str
    titulaire_ou_banc: str
    minutes: int | None
    poste_exact: str
    xg: float | None
    npxg: float | None
    psxg_xgot: float | None
    buts: int | None
    xa: float | None
    xag: float | None
    passes_decisives: int | None
    key_passes: int | None
    sca: int | None
    gca: int | None
    xt: float | None
    passes_progressives: int | None
    courses_progressives: int | None
    xg_chain: float | None
    xg_buildup: float | None
    tacles_interceptions: int | None
    recuperations: int | None
    duels_aeriens_pct: float | None
    fautes_commises: int | None
    fautes_subies: int | None
    cartons_jaunes: int | None
    cartons_rouges: int | None


@dataclass(slots=True)
class GoalkeeperMatchRow:
    """Onglet 3 : Gardiens_Par_Match."""

    match_id: str
    date_utc: str
    equipe: str
    gardien: str
    minutes: int | None
    psxg_plus_minus: float | None
    crosses_stopped_pct: float | None
    opa: int | None


@dataclass(slots=True)
class CorridorMatchRow:
    """Onglet 4 : Couloirs_Match."""

    match_id: str
    date_utc: str
    competition: str
    equipe: str
    adversaire: str
    couloir: str
    pct_attaques: float | None
    xt_genere: float | None
    xt_concede: float | None
    passes_progressives: int | None
    centres: int | None


@dataclass(slots=True)
class ImpactAbsenceRow:
    """Onglet 5 : Impact_Absences."""

    competition: str
    equipe: str
    joueur_cible: str
    condition: str
    nb_matchs: int
    points_par_match: float | None
    npxg: float | None
    xga: float | None
    xt_gauche: float | None
    xt_axe: float | None
    xt_droite: float | None
    sca: float | None
    field_tilt_pct: float | None
    ppda: float | None


@dataclass(slots=True)
class AnalyticsDataset:
    """Conteneur global des 5 tables."""

    mode: str
    title: str
    subtitle: str
    team_matches: list[TeamMatchRow]
    player_matches: list[PlayerMatchRow]
    gk_matches: list[GoalkeeperMatchRow]
    corridors: list[CorridorMatchRow]
    impacts: list[ImpactAbsenceRow]
    metadata: dict[str, Any]
