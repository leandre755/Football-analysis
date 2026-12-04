"""Orchestrateur des 5 modes CLI (Fusion Multi-Providers : FotMob SSR + Opta F24 + StatsBomb)."""

from typing import Any

from fotmob_parser import extract_fotmob_team_payload, parse_fotmob_match_props
from impact_engine import compute_impact_rows, compute_standings_ranks
from io_client import (
    FOTMOB_BASE,
    FootballIOClient,
    NetworkIOError,
    extract_match_utc_string,
    is_strictly_before,
)
from match_parser import parse_single_match_events
from models import (
    AnalyticsDataset,
    CorridorMatchRow,
    GoalkeeperMatchRow,
    ImpactAbsenceRow,
    PlayerMatchRow,
    TeamMatchRow,
)
from opta_f24_parser import enrich_with_opta_f24, extract_opta_match_id_from_props
from sofascore_parser import parse_sofascore_bundle

MAX_MATCHES_SCAN = 40
ParsedTables = tuple[
    list[TeamMatchRow], list[PlayerMatchRow], list[GoalkeeperMatchRow], list[CorridorMatchRow]
]


def _pack_ds(
    mode: str, title: str, sub: str, tables: ParsedTables, imp: list[ImpactAbsenceRow]
) -> AnalyticsDataset:
    return AnalyticsDataset(mode, title, sub, tables[0], tables[1], tables[2], tables[3], imp, {})


def _filter_tables(
    tables: ParsedTables, team_filter: str | None = None, player_filter: str | None = None
) -> ParsedTables | None:
    t_r, p_r, gk_r, c_r = tables
    if team_filter:
        tf = team_filter.lower()
        t_r, p_r, gk_r, c_r = ([r for r in lst if tf in r.equipe.lower()] for lst in tables)
    if player_filter:
        pf = player_filter.lower()
        p_r = [r for r in p_r if pf in r.joueur.lower()]
        if not p_r:
            return None
        pts = {r.equipe for r in p_r}
        t_r, gk_r, c_r = ([r for r in lst if r.equipe in pts] for lst in (t_r, gk_r, c_r))
    return t_r, p_r, gk_r, c_r


def _team_in_sb_match(m: dict[str, Any], team_low: str) -> bool:
    h = str(m.get("home_team", {}).get("home_team_name", "")).lower()
    a = str(m.get("away_team", {}).get("away_team_name", "")).lower()
    return team_low in h or team_low in a


class ModesRunner:
    """Exécute les 5 modes CLI en combinant FotMob SSR + Opta PerformFeeds F24 (22/22 métriques)."""

    def __init__(self, client: FootballIOClient | None = None, provider: str = "auto") -> None:
        self.client = client or FootballIOClient()
        self.provider = provider

    def _parse_and_enrich_fotmob_match(
        self, raw_path_or_url: str, ranks: dict[str, int]
    ) -> ParsedTables:
        path = raw_path_or_url.split("#", maxsplit=1)[0]
        full_url = path if path.startswith("http") else f"{FOTMOB_BASE}{path}"
        m_props = self.client.fetch_fotmob_next_data(path)
        t_r, p_r, gk_r, c_r = parse_fotmob_match_props(m_props, full_url, ranks)
        opta_id = extract_opta_match_id_from_props(m_props)
        if opta_id:
            try:
                opta_payload = self.client.fetch_opta_f24_matchevent(opta_id)
                enrich_with_opta_f24(m_props, opta_payload, t_r, p_r, c_r)
            except NetworkIOError:
                pass
        return t_r, p_r, gk_r, c_r

    def _fetch_fotmob_team_fixtures(
        self, team_query: str, league: str | None, all_competitions: bool, before_iso: str | None
    ) -> tuple[str, list[dict[str, Any]], dict[str, int]]:
        ent = self.client.search_fotmob_entity(team_query, "team")
        page_props = self.client.fetch_fotmob_next_data(f"/teams/{ent['id']}/overview")
        fixtures, ranks = extract_fotmob_team_payload(page_props)
        lq = (league or "").strip().lower()
        valid = [
            f
            for f in fixtures
            if f.get("status", {}).get("finished")
            and is_strictly_before(extract_match_utc_string(f), before_iso)
            and (
                all_competitions
                or not lq
                or lq in str(f.get("tournament", f.get("league", {})).get("name", "")).lower()
            )
        ]
        valid.sort(key=extract_match_utc_string)
        return str(ent["name"]), valid, ranks

    def _ingest_fotmob_fixtures(
        self,
        fixtures: list[dict[str, Any]],
        ranks: dict[str, int],
        team_filter: str | None = None,
        player_filter: str | None = None,
    ) -> ParsedTables:
        acc: ParsedTables = ([], [], [], [])
        for f in fixtures[:MAX_MATCHES_SCAN]:
            raw_url = str(f.get("pageUrl", "")).split("#", maxsplit=1)[0]
            if raw_url:
                parsed = self._parse_and_enrich_fotmob_match(raw_url, ranks)
                for dst, src in zip(
                    acc, _filter_tables(parsed, team_filter, player_filter) or (), strict=False
                ):  # noqa: E501
                    dst.extend(src)
        return acc

    def _load_sb_valid(
        self, league: str | None, all_comp: bool, before_iso: str | None
    ) -> tuple[list[dict[str, Any]], dict[str, dict[str, int | None]]]:
        sched = self.client.fetch_competition_schedule(league, all_competitions=all_comp)
        ranks = compute_standings_ranks(sched, before_iso=before_iso)
        valid = [m for m in sched if is_strictly_before(extract_match_utc_string(m), before_iso)]
        valid.sort(key=extract_match_utc_string)
        return valid, ranks

    def _ingest_statsbomb_events(
        self,
        matches_meta: list[dict[str, Any]],
        ranks_by_comp: dict[str, dict[str, int | None]],
        team_filter: str | None = None,
        player_filter: str | None = None,
    ) -> ParsedTables:
        acc: ParsedTables = ([], [], [], [])
        for m in matches_meta[:MAX_MATCHES_SCAN]:
            m_id, dt_utc = str(m["match_id"]), extract_match_utc_string(m)
            comp = str(m.get("_competition_label", "Competition"))
            events, url = self.client.fetch_statsbomb_events(m_id)
            parsed = parse_single_match_events(
                m_id, dt_utc, comp, f"StatsBomb Open Data ({url})", events, ranks_by_comp.get(comp)
            )
            for dst, src in zip(
                acc, _filter_tables(parsed, team_filter, player_filter) or (), strict=False
            ):  # noqa: E501
                dst.extend(src)
        return acc

    def run_match_mode(
        self, match_id: int | str, before_iso: str | None = None
    ) -> AnalyticsDataset:
        m_str = str(match_id).strip()
        if self.provider != "statsbomb":
            if m_str.startswith(("/matches/", "http")):
                tbls = self._parse_and_enrich_fotmob_match(m_str, {})
                if not is_strictly_before(tbls[0][0].date_utc, before_iso):
                    return AnalyticsDataset("match", "Filtré", "", [], [], [], [], [], {})
                imp = compute_impact_rows(tbls[0], tbls[1], tbls[3])
                title = f"ANALYSE DE MATCH — {tbls[0][0].equipe} vs {tbls[0][0].adversaire}"
                return _pack_ds("match", title, tbls[0][0].date_utc, tbls, imp)
            try:
                bundle = self.client.fetch_sofascore_match_bundle(m_str)
                dt_utc = extract_match_utc_string(bundle.get("event", {}))
                if not is_strictly_before(dt_utc, before_iso):
                    return AnalyticsDataset("match", "Filtré", "", [], [], [], [], [], {})
                tbls = parse_sofascore_bundle(bundle, {})
                imp = compute_impact_rows(tbls[0], tbls[1], tbls[3])
                title = f"ANALYSE DE MATCH — {tbls[0][0].equipe} vs {tbls[0][0].adversaire}"
                return _pack_ds("match", title, dt_utc, tbls, imp)
            except NetworkIOError:
                if self.provider == "sofascore":
                    raise
        sched = self.client.fetch_competition_schedule(None, all_competitions=True)
        meta = next((m for m in sched if str(m.get("match_id")) == m_str), None)
        dt_utc = extract_match_utc_string(meta) if meta else "2022-12-18T17:00:00Z"
        comp = str((meta or {}).get("_competition_label", "FIFA World Cup 2022"))
        if not is_strictly_before(dt_utc, before_iso):
            return AnalyticsDataset("match", f"Match {m_str} filtré", "", [], [], [], [], [], {})
        ranks = compute_standings_ranks(sched, before_iso=dt_utc).get(comp, {})
        events, url = self.client.fetch_statsbomb_events(m_str)
        tbls = parse_single_match_events(
            m_str, dt_utc, comp, f"StatsBomb Open Data ({url})", events, ranks
        )
        imp = compute_impact_rows(tbls[0], tbls[1], tbls[3])
        title = f"ANALYSE DE MATCH — {tbls[0][0].equipe} vs {tbls[0][0].adversaire} ({comp})"
        return _pack_ds("match", title, f"Match ID {m_str} | {dt_utc}", tbls, imp)

    def run_upcoming_mode(
        self, home: str, away: str, league: str, last_n: int = 5, before_iso: str | None = None
    ) -> AnalyticsDataset:
        if self.provider == "statsbomb":
            valid, ranks_by_c = self._load_sb_valid(league, False, before_iso)
            sel, seen = [], set()
            for eq in (home, away):
                for em in [m for m in reversed(valid) if _team_in_sb_match(m, eq.lower())][:last_n]:
                    if int(em["match_id"]) not in seen:
                        seen.add(int(em["match_id"]))
                        sel.append(em)
            sel.sort(key=extract_match_utc_string)
            t_r, p_r, gk_r, c_r = self._ingest_statsbomb_events(sel, ranks_by_c)
            fl = (home.lower(), away.lower())
        else:
            h_n, h_f, h_rk = self._fetch_fotmob_team_fixtures(home, league, False, before_iso)
            a_n, a_f, a_rk = self._fetch_fotmob_team_fixtures(away, league, False, before_iso)
            comb = [*h_f[-last_n:], *a_f[-last_n:]]
            sel_f = list({int(f["id"]): f for f in comb if f.get("id")}.values())
            sel_f.sort(key=extract_match_utc_string)
            t_r, p_r, gk_r, c_r = self._ingest_fotmob_fixtures(sel_f, {**h_rk, **a_rk})
            fl = (h_n.lower(), a_n.lower())
        t_r, p_r, gk_r, c_r = (
            [r for r in lst if any(f in r.equipe.lower() for f in fl)]
            for lst in (t_r, p_r, gk_r, c_r)
        )
        imp = compute_impact_rows(t_r, p_r, c_r)
        title = f"PRÉPARATION MATCH À VENIR — {home} vs {away} ({league}, Last N={last_n})"
        sub = f"Cloisonnement: {league} | --before: {before_iso or 'Aucun'}"
        return _pack_ds("upcoming", title, sub, (t_r, p_r, gk_r, c_r), imp)

    def run_team_mode(
        self,
        team: str,
        league: str | None = None,
        all_competitions: bool = False,
        before_iso: str | None = None,
    ) -> AnalyticsDataset:
        if self.provider == "statsbomb":
            valid, ranks_by_c = self._load_sb_valid(league, all_competitions, before_iso)
            matched = [m for m in valid if _team_in_sb_match(m, team.lower())]
            tbls, eq_label = self._ingest_statsbomb_events(matched, ranks_by_c, team), team
        else:
            eq_label, fix, ranks = self._fetch_fotmob_team_fixtures(
                team, league, all_competitions, before_iso
            )
            tbls = self._ingest_fotmob_fixtures(fix[-15:], ranks, eq_label)
        imp = compute_impact_rows(tbls[0], tbls[1], tbls[3], target_team=eq_label)
        scope = "Toutes Compétitions (sans fusion)" if all_competitions else f"Ligue : {league}"
        title = f"SUIVI ÉQUIPE — {eq_label.upper()} ({scope})"
        return _pack_ds("team", title, f"--before: {before_iso or 'Aucun'}", tbls, imp)

    def run_player_mode(
        self, player: str, league: str, before_iso: str | None = None
    ) -> AnalyticsDataset:
        if self.provider == "statsbomb":
            valid, ranks_by_c = self._load_sb_valid(league, False, before_iso)
            tbls = self._ingest_statsbomb_events(valid, ranks_by_c, player_filter=player)
            p_label = player
        else:
            ent = self.client.search_fotmob_entity(player, "player")
            p_label, t_name = str(ent.get("name", player)), str(ent.get("teamName", ""))
            _, fix, ranks = self._fetch_fotmob_team_fixtures(t_name, league, False, before_iso)
            tbls = self._ingest_fotmob_fixtures(fix[-15:], ranks, player_filter=p_label)
        imp = compute_impact_rows(tbls[0], tbls[1], tbls[3], target_player=p_label)
        title = f"PROFIL JOUEUR — {p_label.upper()} ({league})"
        return _pack_ds("player", title, f"--before: {before_iso or 'Aucun'}", tbls, imp)

    def run_impact_mode(
        self, team: str, player: str, league: str, before_iso: str | None = None
    ) -> AnalyticsDataset:
        ds = self.run_team_mode(team, league, all_competitions=False, before_iso=before_iso)
        imp = compute_impact_rows(ds.team_matches, ds.player_matches, ds.corridors, team, player)
        title = f"IMPACT TITULARISATION — {player.upper()} ({team} | {league})"
        tbls = (ds.team_matches, ds.player_matches, ds.gk_matches, ds.corridors)
        return _pack_ds("impact", title, ds.subtitle, tbls, imp)
