#!/usr/bin/env python3
"""Écrit les faits marquants datés de la campagne du 06/12/2026 dans acteurs/.

- Un seul fait par acteur et par date : si la date est déjà présente dans le fichier, rien n'est ajouté.
- Les fichiers manquants sont créés au modèle standard, les existants reçoivent une ligne
  sous « ## Journal des matchs marquants ».
"""

from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
ACT = ROOT / "acteurs"
DATE = "06/12/2026"

# (dossier, fichier, contexte actuel, fait daté)
ENTRIES = [
    # --- Équipes ---
    ("equipes", "newcastle_united.md", "Premier League (`Matthias Jaissle`)",
     "Perd `0 - 1` chez lui contre Sunderland : `20` tirs et `16` corners à `0` pour `0` but ; `5e` réception sans cage inviolée. Le volume ne transforme pas."),
    ("equipes", "sunderland.md", "Premier League (`Régis Le Bris`)",
     "Gagne `0 - 1` à Newcastle avec `31 %` de possession et `5` tirs, penalty de `Trai Hume` (`45+5`), puis tient à dix contre onze. Bloc bas discipliné."),
    ("equipes", "schalke_04.md", "2. Bundesliga",
     "Reste muet chez lui malgré `13` tirs et `4` grosses occasions en `2e` MT (`0 - 1` contre Dortmund) : `0` but en `5` réceptions."),
    ("equipes", "borussia_dortmund.md", "Bundesliga",
     "Gagne `0 - 1` à Schalke avec `0` tir cadré en `2e` MT : victoire portée par sa `1re` MT et la maladresse adverse."),
    ("equipes", "wolfsburg.md", "2. Bundesliga",
     "Perd `0 - 3` chez lui contre Magdeburg après `4` victoires et `13 : 2` ; `23` tirs, `4` cadrés, `0` but."),
    ("equipes", "magdeburg.md", "2. Bundesliga",
     "Gagne `3 - 0` à Wolfsburg : `3` buts sur `6` tirs cadrés ; `2e` victoire à l'extérieur après Bielefeld."),
    ("equipes", "nordsjaelland.md", "Superligaen",
     "Fait `0 - 0` chez lui contre Lyngby avec `20` tirs, `8` cadrés, `1,88` attendu et `59` touches dans la surface : `0` but, `Kochen` `8` arrêts."),
    ("equipes", "brondby_if.md", "Superligaen",
     "Fait `2 - 2` contre OB après avoir été mené `0 - 2` (`50e`, `53e`), revenu aux `67e` et `88e` ; `11` corners à `4`, `2,27` attendu."),
    ("equipes", "juventus.md", "Serie A (`Luciano Spalletti`)",
     "Gagne `4 - 0` contre Udinese à `69` h de la Coupe : `2,79` de buts attendus cadrés pour `1,24` de création ; l'explosion après la pause se répète même sans fraîcheur."),
    ("equipes", "udinese.md", "Serie A (`Massimo Zanetti`)",
     "`0` tir cadré et `2` ballons dans la surface adverse en `90` min à Turin ; le `3-5-1-1` a tenu `45` min puis rompu (`0 - 4`)."),
    ("equipes", "ac_milan.md", "Serie A",
     "`19` tirs et `1,26` attendu pour `1` seul but contre Parma (`1 - 0`) : le plafond est la finition, pas la création ; but à la `83e`."),
    ("equipes", "genoa.md", "Serie A (`Daniele De Rossi`)",
     "Sans `Østigård`, encaisse `2` buts chez lui contre Torino (`2 - 2`) après le `0 - 4` à l'Inter : la solidité maison dépend du patron axial."),
    ("equipes", "st_pauli.md", "2. Bundesliga",
     "Renverse Heidenheim `2 - 1` : `19` tirs et `2,07` attendu en `2e` MT contre `3` tirs et `0,06`, après une `1re` MT à `0,21`."),
    ("equipes", "heidenheim.md", "2. Bundesliga",
     "Mène `1 - 0` à la pause au Millerntor puis s'effondre en `2e` MT (`3` tirs, `0` cadré, `2` buts encaissés) : profil « marque tôt dehors, s'éteint après » confirmé."),
    ("equipes", "elversberg.md", "Bundesliga",
     "Bat Stuttgart `5 - 2` chez lui : sa production maison (`8` buts en `3` réceptions) se confirme, pas un mirage."),
    ("equipes", "vfb_stuttgart.md", "Bundesliga",
     "Perd `5 - 2` à Elversberg avec `21` tirs mais `4` cadrés (`3,28` attendu, `1,29` après frappe) : la dette de finition continue."),
    ("equipes", "olympique_de_marseille.md", "Ligue 1",
     "Bat Nice `1 - 0` au Vélodrome (`Højbjerg` `90+4`) : `19` tirs et `1,89` attendu contre `0,82`."),
    ("equipes", "ogc_nice.md", "Ligue 1",
     "Perd `0 - 1` à Marseille : `2` grosses occasions manquées, `0` but sur `0,82` attendu."),
    ("equipes", "stade_rennais.md", "Ligue 1",
     "Bat Brest `4 - 3` : `18` tirs et `1,86` attendu ; `Lepaul` doublé (`34e`, `72e`) ; corners `4 - 3`."),
    ("equipes", "rakow_czestochowa.md", "Ekstraklasa",
     "Gagne `5 - 0` à Radomiak : `18` tirs, `4,09` attendus, `6` grosses occasions ; `Makuch` doublé, `2 - 0` à la pause."),
    ("equipes", "genclerbirligi.md", "Süper Lig",
     "Fait `0 - 0` chez lui contre Eyüpspor : `64 %` de possession, `17` tirs, `1,51` attendu (`1,03` après frappe), `10` corners à `4`, `2` grosses occasions manquées."),
    ("equipes", "kocaelispor.md", "Süper Lig",
     "Fait `2 - 2` à Erzurumspor : `15` tirs, `1,68` attendu ; mène `0 - 1` (`53e`), encaisse `2` buts en `4` min (`79e`, `83e`), égalise à `90+2`."),
    # --- Joueurs ---
    ("joueurs", "eder_chaux.md", "Gardien — Independiente Medellín (Primera A)",
     "`8` tirs cadrés subis et `0` but encaissé sur `1,80` attendu contre Atlético Nacional (`2 - 0`)."),
    ("joueurs", "diego_kochen.md", "Gardien — FC Nordsjælland (Superligaen)",
     "`8` arrêts et cage inviolée sur `1,58` après frappe contre Lyngby (`0 - 0`), après un surrégime mesuré de `+1,16` avant le match."),
    ("joueurs", "david_soria.md", "Gardien — Getafe (LaLiga)",
     "`0` arrêt sur `3` tirs cadrés et `3` buts encaissés sur `2,08` attendu contre Valence (`0 - 3`), après `+2,92` buts évités annoncés sur `3` matchs : le surrégime est retombé."),
    ("joueurs", "pedro_lopez.md", "Gardien — Albacete (LaLiga2)",
     "`7` tirs cadrés subis et `0` but encaissé à Ceuta (`0 - 0`) malgré une forme annoncée quasi inconnue."),
    ("joueurs", "bailey_peacock_farrell.md", "Gardien — Blackpool (FA Cup)",
     "Titulaire en FA Cup à Salisbury, `5` tirs cadrés stoppés et cage inviolée (`0 - 3`)."),
    ("joueurs", "marcel_schuhen.md", "Gardien — Darmstadt (2. Bundesliga)",
     "Cage inviolée face à `5` tirs cadrés et `1,68` après frappe de Braunschweig (`1 - 0`, environ `+1,68` buts évités)."),
    ("joueurs", "maduka_okoye.md", "Gardien — Udinese (Serie A)",
     "`4` buts encaissés sur `2,79` de buts attendus cadrés à Turin après `+1,67` contre la Fiorentina : le surrégime ne s'est pas prolongé."),
    ("joueurs", "pontus_dahlberg.md", "Gardien — Lillestrøm (Eliteserien)",
     "`4` buts encaissés sur `7` tirs cadrés à Kristiansund après un surrégime cumulé de `+4,02` : régression brutale vers la moyenne."),
    ("joueurs", "egil_selvik.md", "Gardien — Brest (Ligue 1)",
     "`4` buts encaissés sur `8` tirs cadrés rennais après `+2,86` buts évités mesurés sur `3` matchs."),
    ("joueurs", "jeffrey_de_lange.md", "Gardien — Nice (Ligue 1)",
     "Cage inviolée avec `4` arrêts au Vélodrome après `+4,36` buts évités sur `5` matchs : son surrégime n'a pas cédé ce soir."),
    ("joueurs", "giovanni_daffara.md", "Gardien — Parma (Serie A)",
     "`83` minutes inviolées à San Siro avec `4` arrêts (`1 - 0` défaite) après `-0,98` contre la Roma et `-0,27` à Frosinone : volatilité confirmée dans les deux sens."),
    ("joueurs", "abdessamad_ezzalzouli.md", "Ailier — Real Betis (LaLiga)",
     "Doublé à l'Atlético (`46e`, `90+9e`) alors que la fiche le donnait en panne de finition (`-0,9`) : la forme de finition se retourne d'un match à l'autre."),
    ("joueurs", "arnaut_danjuma.md", "Attaquant — Valence (LaLiga)",
     "Doublé à Getafe (`68e`, `78e`) alors que la fiche le jugeait peu décisif (`-0,3` de finition)."),
    ("joueurs", "amar_dedic.md", "Latéral — Newcastle United (Premier League)",
     "Deux jaunes en trois minutes (`45+4`, `45+7`) contre Sunderland, laissant Newcastle à dix avant la pause."),
    # --- Entraîneurs ---
    ("entraineurs", "travis_binnion.md", "Blackpool (FA Cup)",
     "Premier match de coupe comme entraîneur de Blackpool : victoire `3 - 0` à Salisbury avec `Casey` et `Yates` titulaires."),
    ("entraineurs", "jack_wilshere.md", "Luton Town (FA Cup)",
     "Rotation de `5` titulaires en FA Cup (`Keeley`, `Ashby`, `Odoffin`, `Donley`, `Marshall`) et victoire `4 - 2` à Fylde."),
    # --- Arbitres ---
    ("arbitres", "paul_tierney.md", "Premier League",
     "Newcastle-Sunderland : penalty sifflé (`Hume`, `45+5`) et double jaune de `Dedić` en trois minutes (`45+4`, `45+7`) alors que son profil annonçait `1` seul penalty en `19` matchs. Tendance à re-vérifier."),
    ("arbitres", "victor_garcia_verdura.md", "LaLiga",
     "Athletic-Real Madrid : expulsion de `Tchouaméni` à la `33e` dans un match à `6` jaunes locaux et `27` fautes sifflées, au-dessus de son profil modéré (`4,00` jaunes par match)."),
    ("arbitres", "jacob_karlsen.md", "Superligaen",
     "Horsens-FC København : deux expulsions dans le temps additionnel (`Markgráf` `90e`, entraîneur `Bo Svensson` `90+12`) malgré un profil annoncé permissif."),
]


def main() -> int:
    created = updated = skipped = 0
    for folder, filename, context, fact in ENTRIES:
        path = ACT / folder / filename
        entry = f"- **`{DATE}`** : {fact}"
        if path.exists():
            raw = path.read_bytes()
            crlf = b"\r\n" in raw
            text = raw.decode("utf-8")
            if DATE in text:
                skipped += 1
                continue
            if "## Journal des matchs marquants" not in text:
                text += "\n## Journal des matchs marquants\n"
            text = text.rstrip("\r\n") + "\n" + entry + "\n"
            if crlf:
                text = text.replace("\r\n", "\n").replace("\n", "\r\n")
            path.write_bytes(text.encode("utf-8"))
            updated += 1
        else:
            name = filename.removesuffix(".md").replace("_", " ").title()
            kind = {"equipes": "Équipe", "joueurs": "Joueur", "entraineurs": "Entraîneur", "arbitres": "Arbitre"}[folder]
            content = (
                f"# {name} — {kind}\n\n"
                f"- **Contexte actuel** : {context} *(créé le `2026-12-07`)*\n\n"
                "## Traits durables observés\n- *(à compléter sur plusieurs matchs)*\n\n"
                "## Tendances temporaires (à re-vérifier avant chaque match)\n- *(à compléter)*\n\n"
                "## Journal des matchs marquants\n"
                f"{entry}\n"
            )
            path.write_text(content, encoding="utf-8")
            created += 1
    print(f"créés {created} · mis à jour {updated} · ignorés (date déjà présente) {skipped}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
