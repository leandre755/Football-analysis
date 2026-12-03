"""Sporting, press, and environment collectors (strictly Branch A, zero odds)."""

from football_analysis.collectors.sport.club_environment import scrape_club_environment
from football_analysis.collectors.sport.fbref import scrape_fbref
from football_analysis.collectors.sport.local_press import scrape_local_press
from football_analysis.collectors.sport.statsbomb import scrape_statsbomb
from football_analysis.collectors.sport.the_athletic import scrape_the_athletic
from football_analysis.collectors.sport.transfermarkt import scrape_transfermarkt
from football_analysis.collectors.sport.understat import scrape_understat
from football_analysis.collectors.sport.whoscored import scrape_whoscored

__all__ = [
    "scrape_club_environment",
    "scrape_fbref",
    "scrape_local_press",
    "scrape_statsbomb",
    "scrape_the_athletic",
    "scrape_transfermarkt",
    "scrape_understat",
    "scrape_whoscored",
]
