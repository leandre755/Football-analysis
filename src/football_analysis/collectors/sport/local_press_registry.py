"""Regional daily press outlet registry and localization settings by club/city."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LocalPressProfile:
    """Regional press configuration for a football club."""

    city: str
    outlets: tuple[str, ...]
    hl: str
    gl: str
    ceid: str


CLUB_PRESS_REGISTRY: dict[str, LocalPressProfile] = {
    "marseille": LocalPressProfile("Marseille", ("La Provence", "Le Phocéen"), "fr", "FR", "FR:fr"),
    "olympique de marseille": LocalPressProfile(
        "Marseille", ("La Provence", "Le Phocéen"), "fr", "FR", "FR:fr"
    ),
    "lens": LocalPressProfile("Lens", ("La Voix du Nord", "Lensois.com"), "fr", "FR", "FR:fr"),
    "rc lens": LocalPressProfile("Lens", ("La Voix du Nord", "Lensois.com"), "fr", "FR", "FR:fr"),
    "lille": LocalPressProfile("Lille", ("La Voix du Nord",), "fr", "FR", "FR:fr"),
    "losc": LocalPressProfile("Lille", ("La Voix du Nord",), "fr", "FR", "FR:fr"),
    "lyon": LocalPressProfile("Lyon", ("Le Progrès",), "fr", "FR", "FR:fr"),
    "olympique lyonnais": LocalPressProfile("Lyon", ("Le Progrès",), "fr", "FR", "FR:fr"),
    "saint-etienne": LocalPressProfile("Saint-Étienne", ("Le Progrès",), "fr", "FR", "FR:fr"),
    "paris saint-germain": LocalPressProfile("Paris", ("Le Parisien",), "fr", "FR", "FR:fr"),
    "psg": LocalPressProfile("Paris", ("Le Parisien",), "fr", "FR", "FR:fr"),
    "rennes": LocalPressProfile("Rennes", ("Ouest-France",), "fr", "FR", "FR:fr"),
    "nantes": LocalPressProfile("Nantes", ("Ouest-France",), "fr", "FR", "FR:fr"),
    "brest": LocalPressProfile("Brest", ("Le Télégramme", "Ouest-France"), "fr", "FR", "FR:fr"),
    "nice": LocalPressProfile("Nice", ("Nice-Matin",), "fr", "FR", "FR:fr"),
    "monaco": LocalPressProfile("Monaco", ("Nice-Matin", "Monaco-Matin"), "fr", "FR", "FR:fr"),
    "toulouse": LocalPressProfile("Toulouse", ("La Dépêche",), "fr", "FR", "FR:fr"),
    "montpellier": LocalPressProfile("Montpellier", ("Midi Libre",), "fr", "FR", "FR:fr"),
    "strasbourg": LocalPressProfile(
        "Strasbourg", ("Dernières Nouvelles d'Alsace",), "fr", "FR", "FR:fr"
    ),
    "liverpool": LocalPressProfile("Liverpool", ("Liverpool Echo",), "en-GB", "GB", "GB:en"),
    "everton": LocalPressProfile("Liverpool", ("Liverpool Echo",), "en-GB", "GB", "GB:en"),
    "manchester united": LocalPressProfile(
        "Manchester", ("Manchester Evening News",), "en-GB", "GB", "GB:en"
    ),
    "manchester city": LocalPressProfile(
        "Manchester", ("Manchester Evening News",), "en-GB", "GB", "GB:en"
    ),
    "newcastle": LocalPressProfile("Newcastle", ("ChronicleLive",), "en-GB", "GB", "GB:en"),
    "arsenal": LocalPressProfile(
        "London", ("Football.London", "Evening Standard"), "en-GB", "GB", "GB:en"
    ),
    "chelsea": LocalPressProfile(
        "London", ("Football.London", "Evening Standard"), "en-GB", "GB", "GB:en"
    ),
    "tottenham": LocalPressProfile(
        "London", ("Football.London", "Evening Standard"), "en-GB", "GB", "GB:en"
    ),
    "west ham": LocalPressProfile(
        "London", ("Football.London", "Evening Standard"), "en-GB", "GB", "GB:en"
    ),
    "aston villa": LocalPressProfile("Birmingham", ("Birmingham Mail",), "en-GB", "GB", "GB:en"),
    "barcelona": LocalPressProfile(
        "Barcelona", ("Mundo Deportivo", "Diario Sport"), "es", "ES", "ES:es"
    ),
    "real madrid": LocalPressProfile("Madrid", ("Marca", "Diario AS"), "es", "ES", "ES:es"),
    "atletico madrid": LocalPressProfile("Madrid", ("Marca", "Diario AS"), "es", "ES", "ES:es"),
    "athletic club": LocalPressProfile("Bilbao", ("El Correo",), "es", "ES", "ES:es"),
    "real sociedad": LocalPressProfile("San Sebastián", ("El Diario Vasco",), "es", "ES", "ES:es"),
    "sevilla": LocalPressProfile("Sevilla", ("Estadio Deportivo",), "es", "ES", "ES:es"),
    "napoli": LocalPressProfile("Napoli", ("Il Mattino",), "it", "IT", "IT:it"),
    "juventus": LocalPressProfile("Torino", ("Tuttosport",), "it", "IT", "IT:it"),
    "torino": LocalPressProfile("Torino", ("Tuttosport",), "it", "IT", "IT:it"),
    "inter": LocalPressProfile("Milano", ("La Gazzetta dello Sport",), "it", "IT", "IT:it"),
    "ac milan": LocalPressProfile("Milano", ("La Gazzetta dello Sport",), "it", "IT", "IT:it"),
    "roma": LocalPressProfile(
        "Roma", ("Il Messaggero", "Corriere dello Sport"), "it", "IT", "IT:it"
    ),
    "lazio": LocalPressProfile(
        "Roma", ("Il Messaggero", "Corriere dello Sport"), "it", "IT", "IT:it"
    ),
    "bayern munich": LocalPressProfile("München", ("Abendzeitung", "TZ"), "de", "DE", "DE:de"),
    "borussia dortmund": LocalPressProfile("Dortmund", ("Ruhr Nachrichten",), "de", "DE", "DE:de"),
}

COUNTRY_LOCALE_DEFAULTS: dict[str, tuple[str, str, str]] = {
    "fr": ("fr", "FR", "FR:fr"),
    "gb": ("en-GB", "GB", "GB:en"),
    "uk": ("en-GB", "GB", "GB:en"),
    "es": ("es", "ES", "ES:es"),
    "it": ("it", "IT", "IT:it"),
    "de": ("de", "DE", "DE:de"),
    "pt": ("pt-PT", "PT", "PT:pt-PT"),
    "nl": ("nl", "NL", "NL:nl"),
    "be": ("fr", "BE", "BE:fr"),
}
