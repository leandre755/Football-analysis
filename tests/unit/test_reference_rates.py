"""Unit tests for usual event frequencies and team series (`Note B` starting point)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from football_analysis.collectors.sport.reference_rates import (
    load_matches,
    main,
    parse_utc,
    team_series,
    usual_rates,
)

CUTOFF = parse_utc("2026-12-04T19:00:00Z")


def _write(
    folder: Path,
    match_id: int,
    *,
    ht: tuple[int, int],
    ft: tuple[int, int],
    day: str = "2026-11-01",
    home: int = 1,
    away: int = 2,
    league: int = 47,
    finished: bool = True,
    name: str | None = None,
) -> None:
    events = [
        {"type": "Half", "halfStrShort": label, "homeScore": score[0], "awayScore": score[1]}
        for label, score in (("HT", ht), ("FT", ft))
    ]
    payload = {
        "general": {
            "matchId": str(match_id),
            "matchTimeUTCDate": f"{day}T19:00:00.000Z",
            "homeTeam": {"id": home},
            "awayTeam": {"id": away},
            "leagueId": league,
        },
        "header": {"status": {"finished": finished}},
        "content": {"matchFacts": {"events": {"events": events}}},
    }
    target = folder / (name or f"match_{match_id}.json")
    target.write_text(json.dumps(payload), encoding="utf-8")


def test_only_finished_matches_strictly_before_cutoff_once_each(tmp_path: Path) -> None:
    _write(tmp_path, 1, ht=(0, 0), ft=(1, 0))
    _write(tmp_path, 1, ht=(0, 0), ft=(1, 0), name="match_1_copy.json")
    _write(tmp_path, 2, ht=(0, 0), ft=(0, 0), day="2026-12-04")  # exactly the cut-off
    _write(tmp_path, 3, ht=(0, 0), ft=(0, 0), day="2026-12-09")
    _write(tmp_path, 4, ht=(0, 0), ft=(0, 0), finished=False)
    (tmp_path / "match_5.json").write_text("{broken", encoding="utf-8")

    matches, unreadable, conflicts = load_matches([tmp_path], CUTOFF)

    assert [m.match_id for m in matches] == [1]
    assert unreadable == 1
    assert conflicts == []


def test_usual_rates_use_halftime_and_fulltime(tmp_path: Path) -> None:
    _write(tmp_path, 1, ht=(0, 1), ft=(2, 1))
    _write(tmp_path, 2, ht=(0, 0), ft=(0, 0), day="2026-11-08")
    matches, _, _ = load_matches([tmp_path], CUTOFF)

    rates = usual_rates(matches)

    assert rates["Domicile gagne"] == 0.5
    assert rates["Domicile ne perd pas"] == 1.0
    assert rates["Domicile pas mené à la pause"] == 0.5
    assert rates["Extérieur pas mené à la pause"] == 1.0
    assert rates["Domicile marque après la pause"] == 0.5
    assert rates["Extérieur marque après la pause"] == 0.0
    assert rates["3 buts ou plus"] == 0.5
    assert rates["0 - 0 à la pause"] == 0.5
    assert rates["Extérieur marque avant la pause"] == 0.5
    assert rates["Domicile marque avant la pause"] == 0.0
    assert rates["Domicile marque au plus 1 but"] == 0.5
    assert rates["Extérieur marque au plus 1 but"] == 1.0


def test_team_series_respects_venue_and_competition(tmp_path: Path) -> None:
    _write(tmp_path, 1, ht=(1, 0), ft=(2, 0), home=10, away=20)
    _write(tmp_path, 2, ht=(0, 1), ft=(0, 1), home=10, away=30, day="2026-11-08")
    _write(tmp_path, 3, ht=(1, 0), ft=(1, 0), home=10, away=40, league=99, day="2026-11-15")
    _write(tmp_path, 4, ht=(0, 0), ft=(3, 0), home=20, away=10, day="2026-11-22")
    matches, _, _ = load_matches([tmp_path], CUTOFF)

    assert team_series(matches, 10, True)["Domicile gagne"] == (2, 3)
    assert team_series(matches, 10, True, league_id=47)["Domicile gagne"] == (1, 2)
    assert team_series(matches, 10, False)["Domicile gagne"] == (1, 1)


def test_refuses_naive_time_empty_corpus_and_missing_folder(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="Time zone required"):
        parse_utc("2026-12-04T19:00:00")
    with pytest.raises(ValueError, match="No finished match"):
        usual_rates([])
    with pytest.raises(FileNotFoundError):
        load_matches([tmp_path / "absent"], CUTOFF)


def test_command_line_prints_usual_frequency_and_series(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _write(tmp_path, 1, ht=(0, 0), ft=(2, 1), home=10, away=20)

    code = main(
        [
            "--cache",
            str(tmp_path),
            "--before",
            "2026-12-04T19:00:00Z",
            "--home",
            "10",
            "--away",
            "20",
        ]
    )

    out = capsys.readouterr().out
    assert code == 0
    assert "| 2 buts ou plus | 100% | 1 / 1 | 1 / 1 |" in out
    assert "seules, elles ne prédisent pas le match" in out


def test_result_not_yet_known_at_cutoff_is_excluded(tmp_path: Path) -> None:
    _write(tmp_path, 1, ht=(0, 0), ft=(1, 0), day="2026-12-04")  # starts at 19:00

    assert load_matches([tmp_path], parse_utc("2026-12-04T20:00:00Z"))[0] == []
    assert len(load_matches([tmp_path], parse_utc("2026-12-04T22:00:00Z"))[0]) == 1


def test_malformed_pages_are_counted_and_conflicts_excluded(tmp_path: Path) -> None:
    _write(tmp_path, 1, ht=(0, 0), ft=(1, 0))
    _write(tmp_path, 1, ht=(0, 0), ft=(2, 0), name="match_1_other.json")
    _write(tmp_path, 2, ht=("0", "0"), ft=("1", "0"))  # type: ignore[arg-type]
    (tmp_path / "match_3.json").write_text(
        json.dumps({"general": {}, "header": {"status": None}}), encoding="utf-8"
    )
    _write(tmp_path, 4, ht=(0, 0), ft=(0, 0))
    bom = tmp_path / "match_4.json"
    bom.write_text(bom.read_text(encoding="utf-8"), encoding="utf-8-sig")

    matches, unreadable, conflicts = load_matches([tmp_path], CUTOFF)

    assert [m.match_id for m in matches] == [4]
    assert unreadable == 2
    assert conflicts == [1]


def test_command_line_warns_on_unknown_team_and_empty_corpus(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    args = ["--cache", str(tmp_path), "--before", "2026-12-04T19:00:00Z"]
    with pytest.raises(SystemExit):
        main([*args, "--home", "10", "--away", "20"])
    _write(tmp_path, 1, ht=(0, 0), ft=(2, 1), home=10, away=20)

    main([*args, "--home", "99", "--away", "20"])

    out = capsys.readouterr().out
    assert "aucun match à domicile de l'équipe 99" in out
    assert "Séries : toutes compétitions." in out
