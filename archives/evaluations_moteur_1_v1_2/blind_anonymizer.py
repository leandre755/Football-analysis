"""Anonymize FrozenMatchBundle into blind pre-match packets for Engine 1 causal audit."""

from __future__ import annotations

from dataclasses import asdict
from datetime import datetime
from typing import Any

from football_analysis.engine1.models import (
    FrozenMatchBundle,
    PastMatchRecord,
    PlayerSeasonUsage,
    PreMatchTeamInput,
    RosterAuditResult,
    UnavailablePlayer,
)
from football_analysis.engine1.roster_audit import audit_roster


def rebuild_team(raw: dict[str, Any]) -> PreMatchTeamInput:
    """Reconstruct PreMatchTeamInput dataclass from frozen JSON dict."""
    return PreMatchTeamInput(
        **{
            **raw,
            "target_starter_ids": tuple(raw["target_starter_ids"]),
            "target_starter_names": tuple(raw["target_starter_names"]),
            "unavailable": tuple(UnavailablePlayer(**u) for u in raw["unavailable"]),
            "recent_matches": tuple(
                PastMatchRecord(**{**m, "starter_ids": tuple(m["starter_ids"])})
                for m in raw["recent_matches"]
            ),
            "season_matches": tuple(
                PastMatchRecord(**{**m, "starter_ids": tuple(m["starter_ids"])})
                for m in raw["season_matches"]
            ),
            "players": tuple(PlayerSeasonUsage(**p) for p in raw["players"]),
            "provenance_urls": tuple(raw["provenance_urls"]),
        }
    )


def load_bundle(raw: dict[str, Any]) -> FrozenMatchBundle:
    """Reconstruct FrozenMatchBundle dataclass from frozen JSON dict."""
    return FrozenMatchBundle(
        match_id=raw["match_id"],
        label=raw["label"],
        mode=raw["mode"],
        kickoff_utc=raw["kickoff_utc"],
        frozen_at_utc=raw["frozen_at_utc"],
        competition_id=raw["competition_id"],
        competition_name=raw["competition_name"],
        started_at_freeze=raw["started_at_freeze"],
        home_input=rebuild_team(raw["home_input"]),
        away_input=rebuild_team(raw["away_input"]),
    )


def _parse_utc(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def _build_players_and_map(
    team: PreMatchTeamInput,
    prefix: str,
) -> tuple[list[dict[str, Any]], dict[int, tuple[str, str]], dict[int, PlayerSeasonUsage]]:
    id_map: dict[int, tuple[str, str]] = {}
    p_by_id: dict[int, PlayerSeasonUsage] = {}
    players_out: list[dict[str, Any]] = []
    for idx, p in enumerate(team.players, start=1):
        alias = f"{prefix}_P{idx:02d}"
        id_map[p.player_id] = (alias, p.name)
        p_by_id[p.player_id] = p
        players_out.append(
            {
                "alias": alias,
                "position_group": p.position_group,
                "is_goalkeeper": p.is_goalkeeper,
                "is_center_back": p.is_center_back,
                "season_minutes": p.season_minutes,
                "starts_count": p.starts_count,
                "recent5_minutes": p.recent5_minutes,
                "recent5_starts": p.recent5_starts,
                "npxg_total": p.npxg_total,
                "xa_total": p.xa_total,
                "npxg_xa_per90": p.npxg_xa_per90,
            }
        )
    new_idx = 0
    for pid, pname in zip(team.target_starter_ids, team.target_starter_names, strict=False):
        if pid not in id_map:
            new_idx += 1
            id_map[pid] = (f"{prefix}_NEW{new_idx:02d}", pname)
    return players_out, id_map, p_by_id


def _anonymize_changes(
    audit: RosterAuditResult,
    id_map: dict[int, tuple[str, str]],
    p_by_id: dict[int, PlayerSeasonUsage],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for ch in audit.changes_vs_season:
        out_p = p_by_id.get(ch.out_player_id)
        in_p = p_by_id.get(ch.in_player_id) if ch.in_player_id is not None else None
        in_alias = id_map.get(ch.in_player_id, (None, ""))[0] if ch.in_player_id else None
        rows.append(
            {
                "out_alias": id_map.get(ch.out_player_id, (f"ID_{ch.out_player_id}", ""))[0],
                "out_position": out_p.position_group if out_p else "UNK",
                "out_is_cb": out_p.is_center_back if out_p else False,
                "out_season_minutes": ch.out_season_minutes,
                "out_npxg_xa_per90": out_p.npxg_xa_per90 if out_p else None,
                "in_alias": in_alias,
                "in_position": in_p.position_group
                if in_p
                else ("UNK" if ch.in_player_id else None),
                "in_season_minutes": ch.in_season_minutes,
                "in_npxg_xa_per90": in_p.npxg_xa_per90 if in_p else None,
                "classification": ch.classification,
                "vorp_alpha_delta": ch.vorp_alpha_delta,
                "vorp_tag": ch.vorp_tag,
            }
        )
    return rows


def _anonymize_side(
    team: PreMatchTeamInput,
    kickoff_utc: str,
    prefix: str,
) -> tuple[dict[str, Any], dict[int, tuple[str, str]]]:
    t0 = _parse_utc(kickoff_utc)
    players_out, id_map, p_by_id = _build_players_and_map(team, prefix)
    audit = audit_roster(team)
    recent_out = [
        {
            "days_before_kickoff": round(
                (t0 - _parse_utc(m.utc_time)).total_seconds() / 86400.0, 1
            ),
            "is_home": m.is_home,
            "goals_for": m.goals_for,
            "goals_against": m.goals_against,
            "npxg_for": m.npxg_for,
            "npxg_against": m.npxg_against,
            "psxg_minus_ga": m.psxg_minus_ga,
            "opp_att_idx": m.opp_att_idx,
            "opp_def_idx": m.opp_def_idx,
        }
        for m in team.recent_matches
    ]
    unavail_out = [
        {
            "alias": id_map.get(u.player_id, ("UNKNOWN", ""))[0] if u.player_id else "UNKNOWN",
            "reason": u.reason,
            "status": u.status,
        }
        for u in team.unavailable
    ]
    return (
        {
            "side": prefix,
            "season_matches_played": team.season_matches_played,
            "coach_consecutive_matches": team.coach_consecutive_matches,
            "lineup_status": team.lineup_status,
            "transition": audit.transition,
            "regime": audit.regime,
            "non_neutral_absences": audit.non_neutral_absences,
            "cb_absences": audit.cb_absences,
            "missing_xg_xa_share": audit.missing_xg_xa_share,
            "xi_season_aliases": [id_map[pid][0] for pid in audit.xi_season_ids if pid in id_map],
            "today_xi_aliases": [
                id_map[pid][0] for pid in team.target_starter_ids if pid in id_map
            ],
            "unavailable": unavail_out,
            "changes_vs_season": _anonymize_changes(audit, id_map, p_by_id),
            "recent_matches": recent_out,
            "players_top18": players_out[:18],
        },
        id_map,
    )


def build_blind_packet(
    bundle: FrozenMatchBundle,
    packet_id: str,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Build anonymized packet + private reverse-mapping dict (never exposed to blind agent)."""
    h_anon, h_map = _anonymize_side(bundle.home_input, bundle.kickoff_utc, "HOME")
    a_anon, a_map = _anonymize_side(bundle.away_input, bundle.kickoff_utc, "AWAY")
    packet = {
        "packet_id": packet_id,
        "inter_league": bundle.home_input.domestic_league_id
        != bundle.away_input.domestic_league_id,
        "home": h_anon,
        "away": a_anon,
    }
    reverse_map = {
        "packet_id": packet_id,
        "label": bundle.label,
        "match_id": bundle.match_id,
        "home_team": bundle.home_input.team_name,
        "away_team": bundle.away_input.team_name,
        "alias_to_player": {
            **{
                alias: {"player_id": pid, "name": name, "side": "home"}
                for pid, (alias, name) in h_map.items()
            },
            **{
                alias: {"player_id": pid, "name": name, "side": "away"}
                for pid, (alias, name) in a_map.items()
            },
        },
    }
    return packet, reverse_map


def serialize_dataclass(obj: Any) -> dict[str, Any]:
    """Serialize frozen dataclass tree cleanly to JSON-compatible dict."""
    return asdict(obj)
