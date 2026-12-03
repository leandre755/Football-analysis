"""Orchestrateur des 5 modes CLI (match, upcoming, team, player, impact)."""

from typing import Any

from .impact_engine import compute_impact_rows, compute_standings_ranks
from .io_client import FootballIOClient, extract_match_utc_string, is_strictly_before
from .match_parser import parse_single_match_events
from .models import (
    AnalyticsDataset,
    CorridorMatchRow,
    GoalkeeperMatchRow,
    PlayerMatchRow,
    TeamMatchRow,
)

MAX_MATCHES_SCAN = 40
ParsedTables = tuple[
    list[TeamMatchRow],
    list[PlayerMatchRow],
    list[GoalkeeperMatchRow],
    list[CorridorMatchRow],
]


class ModesRunner:
    """Exécute l'un des 5 modes CLI en respectant le mur temporel --before."""

    def __init__(self, client: FootballIOClient | None = None) -> None:
        self.client = client or FootballIOClient()

    def _ingest_matches(
        self,
        matches_meta: list[dict[str, Any]],
        ranks_by_comp: dict[str, dict[str, int | None]],
        team_filter: str | None = None,
        player_filter: str | None = None,
    ) -> ParsedTables:
        all_t: list[TeamMatchRow] = []
        all_p: list[PlayerMatchRow] = []
        all_gk: list[GoalkeeperMatchRow] = []
        all_c: list[CorridorMatchRow] = []
        for m in matches_meta[:MAX_MATCHES_SCAN]:
            m_id = str(m["match_id"])
            dt_utc = extract_match_utc_string(m)
            c_raw = m.get("competition", {}).get("competition_name", "Competition")
            comp = str(m.get("_competition_label", c_raw))
            events, url = self.client.fetch_statsbomb_events(m_id)
            prov = f"StatsBomb Open Data ({url})"
            t_r, p_r, gk_r, c_r = parse_single_match_events(
                m_id, dt_utc, comp, prov, events, ranks_by_comp.get(comp, {})
            )
            if team_filter:
                tf = team_filter.lower()
                t_r = [r for r in t_r if tf in r.equipe.lower()]
                p_r = [r for r in p_r if tf in r.equipe.lower()]
                gk_r = [r for r in gk_r if tf in r.equipe.lower()]
                c_r = [r for r in c_r if tf in r.equipe.lower()]
            if player_filter:
                pf = player_filter.lower()
                mp = [r for r in p_r if pf in r.joueur.lower()]
                if not mp:
                    continue
                p_teams = {r.equipe for r in mp}
                p_r = mp
                t_r = [r for r in t_r if r.equipe in p_teams]
                gk_r = [r for r in gk_r if r.equipe in p_teams]
                c_r = [r for r in c_r if r.equipe in p_teams]
            all_t.extend(t_r)
            all_p.extend(p_r)
            all_gk.extend(gk_r)
            all_c.extend(c_r)
        return all_t, all_p, all_gk, all_c

    def run_match_mode(
        self, match_id: int | str, before_iso: str | None = None
    ) -> AnalyticsDataset:
        """Mode 1 : --mode match --match-id <ID>."""
        schedule = self.client.fetch_competition_schedule(None, all_competitions=True)
        meta = next((m for m in schedule if str(m.get("match_id")) == str(match_id)), None)
        dt_utc = extract_match_utc_string(meta) if meta else "2022-12-18T17:00:00Z"
        default_comp = "FIFA World Cup 2022"
        comp = str(meta.get("_competition_label", default_comp)) if meta else default_comp
        if not is_strictly_before(dt_utc, before_iso):
            return AnalyticsDataset(
                "match", f"Match {match_id} filtré par --before", "", [], [], [], [], [], {}
            )
        ranks = compute_standings_ranks(schedule, before_iso=dt_utc).get(comp, {})
        events, url = self.client.fetch_statsbomb_events(match_id)
        t_r, p_r, gk_r, c_r = parse_single_match_events(
            str(match_id), dt_utc, comp, f"StatsBomb Open Data ({url})", events, ranks
        )
        impacts = compute_impact_rows(t_r, p_r, c_r)
        title = f"ANALYSE DE MATCH — {t_r[0].equipe} vs {t_r[0].adversaire} ({comp})"
        sub = f"Match ID {match_id} | Date UTC: {dt_utc}"
        return AnalyticsDataset("match", title, sub, t_r, p_r, gk_r, c_r, impacts, {})

    def run_upcoming_mode(
        self,
        home: str,
        away: str,
        league: str,
        last_n: int = 5,
        before_iso: str | None = None,
    ) -> AnalyticsDataset:
        """Mode 2 : --mode upcoming --home <eq1> --away <eq2> --league <ligue>."""
        schedule = self.client.fetch_competition_schedule(league, all_competitions=False)
        ranks_by_comp = compute_standings_ranks(schedule, before_iso=before_iso)
        valid = sorted(
            [m for m in schedule if is_strictly_before(extract_match_utc_string(m), before_iso)],
            key=extract_match_utc_string,
            reverse=True,
        )
        selected: list[dict[str, Any]] = []
        seen: set[int] = set()
        for eq in (home, away):
            el = eq.lower()
            matches_eq = [
                m
                for m in valid
                if el in str(m.get("home_team", {}).get("home_team_name", "")).lower()
                or el in str(m.get("away_team", {}).get("away_team_name", "")).lower()
            ][:last_n]
            for em in matches_eq:
                if int(em["match_id"]) not in seen:
                    seen.add(int(em["match_id"]))
                    selected.append(em)
        selected.sort(key=extract_match_utc_string)
        t_r, p_r, gk_r, c_r = self._ingest_matches(selected, ranks_by_comp)
        fl = (home.lower(), away.lower())
        t_r = [r for r in t_r if any(f in r.equipe.lower() for f in fl)]
        p_r = [r for r in p_r if any(f in r.equipe.lower() for f in fl)]
        gk_r = [r for r in gk_r if any(f in r.equipe.lower() for f in fl)]
        c_r = [r for r in c_r if any(f in r.equipe.lower() for f in fl)]
        impacts = compute_impact_rows(t_r, p_r, c_r)
        title = f"PRÉPARATION MATCH À VENIR — {home} vs {away} ({league}, Last N={last_n})"
        sub = f"Cloisonnement: {league} | --before: {before_iso or 'Aucun'}"
        return AnalyticsDataset("upcoming", title, sub, t_r, p_r, gk_r, c_r, impacts, {})

    def run_team_mode(
        self,
        team: str,
        league: str | None = None,
        all_competitions: bool = False,
        before_iso: str | None = None,
    ) -> AnalyticsDataset:
        """Mode 3 : --mode team --team <equipe> (--league <ligue> | --all-competitions)."""
        schedule = self.client.fetch_competition_schedule(league, all_competitions=all_competitions)
        ranks_by_comp = compute_standings_ranks(schedule, before_iso=before_iso)
        tl = team.lower()
        matched = sorted(
            [
                m
                for m in schedule
                if is_strictly_before(extract_match_utc_string(m), before_iso)
                and (
                    tl in str(m.get("home_team", {}).get("home_team_name", "")).lower()
                    or tl in str(m.get("away_team", {}).get("away_team_name", "")).lower()
                )
            ],
            key=extract_match_utc_string,
        )
        t_r, p_r, gk_r, c_r = self._ingest_matches(matched, ranks_by_comp, team_filter=team)
        impacts = compute_impact_rows(t_r, p_r, c_r, target_team=team)
        scope = "Toutes Compétitions (sans fusion)" if all_competitions else f"Ligue : {league}"
        title = f"SUIVI ÉQUIPE — {team.upper()} ({scope})"
        sub = f"--before: {before_iso or 'Aucun'}"
        return AnalyticsDataset("team", title, sub, t_r, p_r, gk_r, c_r, impacts, {})

    def run_player_mode(
        self, player: str, league: str, before_iso: str | None = None
    ) -> AnalyticsDataset:
        """Mode 4 : --mode player --player <nom_ou_id> --league <ligue>."""
        schedule = self.client.fetch_competition_schedule(league, all_competitions=False)
        ranks_by_comp = compute_standings_ranks(schedule, before_iso=before_iso)
        valid = sorted(
            [m for m in schedule if is_strictly_before(extract_match_utc_string(m), before_iso)],
            key=extract_match_utc_string,
        )
        t_r, p_r, gk_r, c_r = self._ingest_matches(valid, ranks_by_comp, player_filter=player)
        impacts = compute_impact_rows(t_r, p_r, c_r, target_player=player)
        title = f"PROFIL JOUEUR — {player.upper()} ({league})"
        sub = f"--before: {before_iso or 'Aucun'}"
        return AnalyticsDataset("player", title, sub, t_r, p_r, gk_r, c_r, impacts, {})

    def run_impact_mode(
        self, team: str, player: str, league: str, before_iso: str | None = None
    ) -> AnalyticsDataset:
        """Mode 5 : --mode impact --team <equipe> --player <nom_ou_id> --league <ligue>."""
        ds = self.run_team_mode(
            team=team, league=league, all_competitions=False, before_iso=before_iso
        )
        impacts = compute_impact_rows(
            ds.team_matches, ds.player_matches, ds.corridors, target_team=team, target_player=player
        )
        title = f"IMPACT TITULARISATION — {player.upper()} ({team} | {league})"
        return AnalyticsDataset(
            "impact",
            title,
            ds.subtitle,
            ds.team_matches,
            ds.player_matches,
            ds.gk_matches,
            ds.corridors,
            impacts,
            {},
        )
