"""Mémoire acteurs de la campagne UCL du 08/12/2026 (Double-Aveugle, 0 cote).

Écrit une entrée datée dans les fiches existantes et crée les fiches manquantes
selon le modèle standard de acteurs/README.md.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ACT = ROOT / "acteurs"
DATE = "08/12/2026"

# (dossier, nom de fichier sans .md) -> contenu à AJOUTER au journal
APPEND = {
    ("equipes", "bayern_munchen"): f"""- **`{DATE}` — Bayern München vs Slavia Prague (Ligue des Champions, analyse pré-match)** : huit absents, dont `Kane`, `Musiala`, `Gnabry`, `Upamecano` et les deux gardiens (`Neuer`, `Urbig`) : `Ulreich` débute. Sur les `5` matchs européens du pack, le Bayern marque `11` de ses `13` buts après la pause (surrégime en `1re` MT à ne pas reconduire). Prédiction retenue : *le Bayern ne perd pas* (`7,4 / 10`).""",
    ("equipes", "fc_barcelona"): f"""- **`{DATE}` — Barcelona vs Manchester City (Ligue des Champions, analyse pré-match)** : sans `Lamine Yamal`, `Pedri`, `de Jong`, `Christensen` et `3` autres, la création repose sur `Raphinha`, `Fermín` et `Gavi`. `8` buts marqués en `2` réceptions européennes pour `1` encaissé, mais le `0 - 0` à la pause est le score de mi-temps le plus probable (`37 %`). Prédiction retenue : *au moins `2` buts dans le match* (`8,2 / 10`).""",
    ("equipes", "galatasaray"): f"""- **`{DATE}` — AEK Athens vs Galatasaray (Ligue des Champions, analyse pré-match)** : `3` victoires européennes de suite mais `+4,49` buts au-dessus de ses attendus (`9` buts pour `4,51` attendus) : surrégime appelé à retomber. Sans `Osimhen` ni `Leão` (blessés), l'attaque change de visage. Invaincu sur les `10` derniers matchs toutes compétitions (presse).""",
    ("equipes", "manchester_city"): f"""- **`{DATE}` — Barcelona vs Manchester City (Ligue des Champions, analyse pré-match)** : quasi au complet (`Cherki`, `Kovačić` absents seulement), `5` buts en `2` déplacements européens et `2` secondes périodes très riches. `Donnarumma` irrégulier (`−2,09`, `−0,99`, `−1,32` sur trois matchs du pack).""",
    ("equipes", "napoli"): f"""- **`{DATE}` — Napoli vs Club Brugge (Ligue des Champions, analyse pré-match)** : `2,49` buts attendus concédés par match européen, sans `Meret`, `Buongiorno` ni `Lobotka`. `Højlund` en panne de finition (mémoire du `05/12` : `2,42` attendus sans but). `De Bruyne` de retour dans le groupe selon la presse, statut titulaire `null`. Prédiction retenue : *les deux équipes marquent* (`7,1 / 10`).""",
    ("equipes", "paris_saint_germain"): f"""- **`{DATE}` — Aston Villa vs Paris Saint-Germain (Ligue des Champions, analyse pré-match)** : invaincu en Europe (`4` victoires `1` nul), `10` buts en `2` déplacements (`4 - 2` à City, `6 - 0` à Villarreal), sans `Kvaratskhelia` ni `Doué` ; `Fabián Ruiz` entre absence (pack) et retour (presse). `22` buts pour environ `14,2` attendus : surrégime offensif. Prédiction retenue : *plus de `2,5` buts* (`7,7 / 10`).""",
    ("equipes", "rb_leipzig"): f"""- **`{DATE}` — Manchester United vs RB Leipzig (Ligue des Champions, analyse pré-match)** : `2,16` buts attendus concédés par match, `8` buts pris en `2` déplacements européens, sans `Seiwald` devant la charnière ; `Lukeba` titulaire. Confirme la fragilité défensive documentée le `29/11` et le `02/12`. Prédiction retenue : *plus de `2,5` buts* (`7,5 / 10`).""",
    ("equipes", "roma"): f"""- **`{DATE}` — Roma vs Sporting CP (Ligue des Champions, analyse pré-match)** : `5` matchs européens avec au moins un but marqué (`12` buts), `7` buts en `2` réceptions, `Malen` et `Soulé` portent la `1re` période (mémoire du `04/12`). `10` buts encaissés pour `7,46` attendus. Prédiction retenue : *la Roma marque* (`8,0 / 10`).""",
    ("equipes", "sporting_cp"): f"""- **`{DATE}` — Roma vs Sporting CP (Ligue des Champions, analyse pré-match)** : `2` victoires à l'extérieur européen (`2 - 0` à Lens, `1 - 0` à Shakhtar) avec `0` but encaissé, mais sur `3,10` buts attendus concédés : les cages inviolées tiennent au gardien. À domicile, `2 - 3` contre LASK malgré `5` grosses occasions créées.""",
    ("equipes", "viking"): f"""- **`{DATE}` — Viking vs Feyenoord (Ligue des Champions, analyse pré-match)** : `7` buts en `2` réceptions européennes, dont le `3 - 3` contre le Bayern après `2 - 0` à la pause (`0,72` attendu seulement : surrégime de finition). Défense perméable (`2,33` attendus concédés par match) et gardien `Østbø` en déficit sur `3` de ses `4` matchs. Prédiction retenue : *les deux équipes marquent* (`7,0 / 10`).""",
}

NEW = {
    ("equipes", "villarreal"): """# Villarreal CF — Équipe

- **Contexte actuel** : LaLiga / Ligue des Champions (`Íñigo Pérez` depuis novembre 2026, `4-4-2`) *(mis à jour le `2026-12-08`)*

## Traits durables observés
- **Attaque prolifique mais défense très ouverte en Europe (`5` matchs du pack `08/12/2026`)** : `9` buts marqués pour `14` encaissés, `2,05` buts attendus concédés par match ; le `0 - 6` contre le PSG et le `3 - 4` à Liverpool pèsent lourd contre les cadors.

## Tendances temporaires (à re-vérifier avant chaque match)
- `Gerard Moreno` et `Ayoze` de retour en attaque avec jusqu'à `7` changements par rapport au dernier match de Liga (presse du `08/12`).
- Surrégime offensif (`9` buts pour `6,06` attendus) à surveiller.

## Journal des matchs marquants
- **`08/12/2026` — Villarreal vs Sabah FK (analyse pré-match)** : `5` matchs européens, dont `2` à domicile (`3 - 1` Naples, `0 - 6` PSG). Prédiction retenue : *plus de `2,5` buts* (`7,5 / 10`) face à une défense azerbaïdjanaise concédant `3,23` attendus par match.
""",
    ("equipes", "sabah_fk"): """# Sabah FK — Équipe

- **Contexte actuel** : Championnat d'Azerbaïdjan / Ligue des Champions (`Valdas Dambrauskas`, `4-2-3-1`) *(mis à jour le `2026-12-08`)*

## Traits durables observés
- **Défense la plus perméable du pack UCL (`08/12/2026`)** : `16` buts encaissés en `5` matchs européens, `3,23` buts attendus concédés par match, aucune cage inviolée dehors.

## Tendances temporaires (à re-vérifier avant chaque match)
- **Gardien `Stas Pokatilov` en surrégime** : `+1,40`, `+1,04`, `+0,74`, `+1,04` sur ses quatre derniers matchs malgré le volume d'occasions concédées.
- `Aden McCarthy` suspendu pour ce match : `4,13` attendus encaissés sans lui contre `3,00` avec lui (onglet Impact_Absences).

## Journal des matchs marquants
- **`08/12/2026` — Villarreal vs Sabah FK (analyse pré-match)** : `1` victoire (`2 - 0` Slavia) en `5` matchs européens ; `1` but marqué seulement en `2` déplacements.
""",
    ("equipes", "slavia_prague"): """# Slavia Prague — Équipe

- **Contexte actuel** : Chance Liga / Ligue des Champions (`Jindřich Trpišovský`, `3-4-3` attendu) *(mis à jour le `2026-12-08`)*

## Traits durables observés
- **Crée beaucoup, marque peu (`08/12/2026`)** : `8,29` buts attendus créés sur `5` matchs européens pour `5` buts seulement, `0` victoire. Elle a obtenu `13` corners à `0` contre Villarreal en perdant `0 - 1`.

## Tendances temporaires (à re-vérifier avant chaque match)
- Sans `Provod` (créateur majeur), `Šturm` et plusieurs défenseurs sur ce match.

## Journal des matchs marquants
- **`08/12/2026` — Bayern München vs Slavia Prague (analyse pré-match)** : `2 - 2` à Fenerbahçe et `2 - 3` contre Lens comme meilleurs contenus ; `1 - 2` contre Arsenal chez elle.
""",
    ("equipes", "aston_villa"): """# Aston Villa — Équipe

- **Contexte actuel** : Premier League / Ligue des Champions (`Unai Emery`, `4-2-3-1`) *(mis à jour le `2026-12-08`)*

## Traits durables observés
- **Machine à domicile en Europe (`08/12/2026`)** : `9` buts marqués pour `1` encaissé en `2` réceptions européennes (`6 - 0` Fenerbahçe, `3 - 1` Viking), `2` premières périodes à `5 - 0`.

## Tendances temporaires (à re-vérifier avant chaque match)
- Vient de combler trois buts de retard pour faire `3 - 3` contre Crystal Palace (presse du `08/12`) : moral haut, défense exposée.
- Sans `Mings`, `Ruggeri` et `Onana` sur ce match.

## Journal des matchs marquants
- **`08/12/2026` — Aston Villa vs PSG (analyse pré-match)** : `3` victoires `2` défaites européennes, dont `0 - 3` à Barcelone et `0 - 1` au Galatasaray dehors. Prédiction retenue : *plus de `2,5` buts* (`7,7 / 10`).
""",
    ("equipes", "feyenoord"): """# Feyenoord — Équipe

- **Contexte actuel** : Eredivisie / Ligue des Champions (`Giovanni van Bronckhorst`, `4-3-3`) *(mis à jour le `2026-12-08`)*

## Traits durables observés
- **Fragile à l'extérieur en Europe (`08/12/2026`)** : `1` but marqué pour `6` encaissés en `2` déplacements européens (`1 - 5` Barcelone, `0 - 1` Betis), `0` point.

## Tendances temporaires (à re-vérifier avant chaque match)
- **Crise profonde** : `9` matchs sans victoire toutes compétitions (presse du `07/12`), `6` blessés dont `4` défenseurs sur ce match, charnière et latéraux inédits.
- `Tjark Ernst` irrégulier (`−1,13`, `+0,01`, `+1,10`, `−0,91`) ; `Kastenmeier` titulaire ce soir.

## Journal des matchs marquants
- **`08/12/2026` — Viking vs Feyenoord (analyse pré-match)** : `4` défaites en `5` matchs européens, `4` buts marqués seulement. Prédiction retenue : *les deux équipes marquent* (`7,0 / 10`) contre Viking.
""",
    ("equipes", "manchester_united"): """# Manchester United — Équipe

- **Contexte actuel** : Premier League / Ligue des Champions (`Mauricio Pochettino`, `4-2-3-1`) *(mis à jour le `2026-12-08`)*

## Traits durables observés
- **Fort à Old Trafford sur cet échantillon européen (`08/12/2026`)** : `7` buts marqués pour `2` encaissés en `2` réceptions (`4 - 0` Sabah, `3 - 2` Roma après `0 - 2` à la pause), `4` buts en `2` secondes périodes à domicile.

## Tendances temporaires (à re-vérifier avant chaque match)
- **Sept absents** ce soir, dont `3` centraux (`Maguire`, `Martínez`, `Yoro`), `2` milieux (`Baleba`, `Ugarte`) et `Šeško` : charnière `de Ligt`–`Heaven` inédite.
- Fronde des supporters : blocage de Carrington samedi (`95` minutes de retard), risque de sanction UEFA (presse du `07/12`).

## Journal des matchs marquants
- **`08/12/2026` — Manchester United vs RB Leipzig (analyse pré-match)** : `2` victoires `1` nul `2` défaites européennes ; `1 - 4` à Como et `0 - 2` à l'Atlético dehors. Prédiction retenue : *plus de `2,5` buts* (`7,5 / 10`).
""",
    ("equipes", "aek_athens"): """# AEK Athens — Équipe

- **Contexte actuel** : Super League Grèce / Ligue des Champions (`Marko Nikolić`, `4-3-1-2`) *(mis à jour le `2026-12-08`)*

## Traits durables observés
- **S'effondre en seconde période en Europe (`08/12/2026`)** : `8` de ses `12` buts encaissés en `2e` MT sur `5` matchs, `2` buts marqués seulement après la pause.
- **Crée plus qu'il ne marque** : `1,11` but attendu créé par match pour `5` buts au total.

## Tendances temporaires (à re-vérifier avant chaque match)
- `Thomas Strakosha` remplace `Brignoli` dans les buts (`−0,60` à Como, `0 %` de centres captés).
- Sans `Varga`, `Arriaga`, `Zubkov`.

## Journal des matchs marquants
- **`08/12/2026` — AEK Athens vs Galatasaray (analyse pré-match)** : `1` victoire (`1 - 0` LASK) et `4` défaites européennes ; `5` grosses occasions pour `1` but à Shakhtar. Prédiction retenue : *l'AEK marque* (`7,8 / 10`).
""",
    ("equipes", "club_brugge"): """# Club Brugge — Équipe

- **Contexte actuel** : Jupiler Pro League / Ligue des Champions (`Ivan Leko`, `4-1-4-1`) *(mis à jour le `2026-12-08`)*

## Traits durables observés
- **Défense très exposée en Europe (`08/12/2026`)** : `2,89` buts attendus concédés par match, `10` buts pris pour `14,44` attendus sur `5` matchs (gardien en surrégime global).
- **Dangereux à l'extérieur** : `2` victoires en `2` déplacements européens (`4 - 3` à l'Inter, `2 - 1` au PSV), `6` buts marqués.

## Tendances temporaires (à re-vérifier avant chaque match)
- **Crise déclarée** : `3` défaites de suite (Liverpool `0 - 3`, Standard `1 - 3`, Beveren `1 - 2` en Coupe), entraîneur qui parle d'un « moment très difficile » (presse du `07/12`).
- `Yann Sommer` aux cages ; `Tresoldi` en forme (`3` buts et `2,18` attendus contre l'Inter).

## Journal des matchs marquants
- **`08/12/2026` — Napoli vs Club Brugge (analyse pré-match)** : `3` victoires `2` défaites européennes malgré la crise domestique. Prédiction retenue : *les deux équipes marquent* (`7,1 / 10`).
""",
}

REFEREES = {
    "irfan_peljto": ("Irfan Peljto", "Bosnie-Herzégovine", "`10` matchs mesurés : `3,9` jaunes par match, `3` rouges, `6` penaltys, `20,33` fautes sifflées"),
    "andrea_colombo": ("Andrea Colombo", "Italie", "`30` matchs mesurés : `4,47` jaunes par match (au-dessus), `1` rouge, `5` penaltys, `26,59` fautes sifflées"),
    "goga_kikacheishvili": ("Goga Kikacheishvili", "Géorgie", "`5` matchs mesurés seulement : `2,6` jaunes par match (en dessous), `0` rouge, `1` penalty, `28,2` fautes sifflées"),
    "alejandro_jose_hernandez_hernandez": ("Alejandro José Hernández Hernández", "Espagne", "`38` matchs mesurés : `5,76` jaunes par match (très au-dessus), `13` rouges, `22` penaltys, `24,76` fautes sifflées"),
    "istvan_kovacs": ("István Kovács", "Roumanie", "`34` matchs mesurés : `5,03` jaunes par match (au-dessus), `7` rouges, `18` penaltys, `25,62` fautes sifflées"),
    "davide_massa": ("Davide Massa", "Italie", "`35` matchs mesurés : `4,43` jaunes par match (au-dessus), `6` rouges, `6` penaltys, `26,46` fautes sifflées"),
    "clement_turpin": ("Clément Turpin", "France", "`35` matchs mesurés : `3,09` jaunes par match (en dessous), `5` rouges, `11` penaltys, `23,17` fautes sifflées"),
    "sandro_scharer": ("Sandro Schärer", "Suisse", "`21` matchs mesurés : `3,95` jaunes par match, `3` rouges, `5` penaltys, `28,48` fautes sifflées"),
    "felix_zwayer": ("Felix Zwayer", "Allemagne", "`34` matchs mesurés : `4,29` jaunes par match (au-dessus), `3` rouges, `10` penaltys, `20,47` fautes sifflées"),
}

PLAYERS = {
    "tajon_buchanan": ("Tajon Buchanan", "Villarreal", "`08/12/2026`", "Ailier : `1,3` d'implication de but attendue (xGI) et le meilleur créateur du Villarreal sur le pack ; `1,1` passe attendue contre Dortmund."),
    "joy_lance_mickels": ("Joy-Lance Mickels", "Sabah FK", "`08/12/2026`", "Attaquant : `1,2` xGI, `1` but et `0,42` attendu contre Dortmund ; `1` but et `0,98` cadré attendu contre Slavia."),
    "michael_olise": ("Michael Olise", "Bayern München", "`08/12/2026`", "Ailier droit : `2` buts, `0,55` passe attendue et `15` actions créatrices contre Bodø/Glimt ; `12` courses progressives. Cœur de l'attaque bavaroise, frein majeur des corners quand il manque (`4` corners à Hambourg contre `8,6` de moyenne)."),
    "raphinha": ("Raphinha", "FC Barcelona", "`08/12/2026`", "Attaquant : porte la création catalane quand `Yamal` manque ; `2` buts et `1,40` attendus cadrés contre Feyenoord."),
    "rasmus_hojlund": ("Rasmus Højlund", "Napoli", "`08/12/2026`", "Avant-centre : `2,42` buts attendus sans but sur la série avant le `08/12`, `6,0` de note contre Sassuolo ; panne de finition documentée."),
    "nicolo_tresoldi": ("Nicolò Tresoldi", "Club Brugge", "`08/12/2026`", "Avant-centre : `3` buts pour `2,18` attendus contre l'Inter ; finisseur efficace du pack brugeois."),
    "erling_haaland": ("Erling Haaland", "Manchester City", "`08/12/2026`", "Avant-centre : `2` buts sur `2,94` attendus (en dette selon la mémoire acteurs), `2` buts et `0,86` attendu contre Porto, `2` buts contre le PSG."),
    "baris_alper_yilmaz": ("Barış Alper Yılmaz", "Galatasaray", "`08/12/2026`", "Attaquant polyvalent : `2` buts (dont un penalty) contre Rizespor le `04/12`, utilisé en pointe sans `Osimhen`."),
    "vanja_milinkovic_savic": ("Vanja Milinković-Savić", "Napoli", "`08/12/2026`", "Gardien : `11` arrêts à Villarreal (`+` sur la soirée), `0` à `15,8 %` de centres captés selon la mémoire acteurs : fort sur sa ligne, faible dans les airs."),
    "ugurcan_cakir": ("Uğurcan Çakır", "Galatasaray", "`08/12/2026`", "Gardien : `−0,89`, `−0,73`, `+0,18`, `+1,41`, `0,00` sur les matchs du pack : irrégulier, avec un pic récent."),
}

COACHES = {
    "vincent_kompany": ("Vincent Kompany", "Bayern München", "`08/12/2026`", "Gère un effectif décimé (`Kane`, `Musiala`, `Gnabry`, `Upamecano`, `Neuer`, `Urbig` absents) sans changer de plan : il maintient le pressing haut et le `4-2-3-1`. Son équipe marque `11` de ses `13` buts européens après la pause."),
    "hansi_flick": ("Hansi Flick", "FC Barcelona", "`08/12/2026`", "Maintient la ligne très haute et le `4-2-3-1` même sans `Yamal`, `Pedri` ni `de Jong` ; sans eux, la création repose sur `Raphinha`, `Fermín` et `Gavi`. Profil « rouleau compresseur » décrit dans la fiche équipe."),
    "enzo_maresca": ("Enzo Maresca", "Manchester City", "`08/12/2026`", "Aligne son onze quasi complet à Barcelone (`Cherki`, `Kovačić` absents seulement) et gère ses temps forts par un banc profond ; son City est décrit comme un monstre de `2e` mi-temps à l'extérieur."),
    "luis_enrique": ("Luis Enrique", "Paris Saint-Germain", "`08/12/2026`", "Assume le jeu haut (`Hakimi` et `Nuno Mendes` très avancés) même sans `Kvaratskhelia` ni `Doué` ; son PSG gère quand il mène (Toulouse `0 - 2` puis gestion)."),
    "unai_emery": ("Unai Emery", "Aston Villa", "`08/12/2026`", "Reçoit le PSG avec un `4-2-3-1` compact à double pivot (`Kamara`–`João Gomes`) ; son équipe a comblé trois buts de retard contre Crystal Palace, signe d'une équipe qui ne lâche pas mais s'expose."),
    "gian_piero_gasperini": ("Gian Piero Gasperini", "Roma", "`08/12/2026`", "`3-4-2-1` avec `Soulé` et `Mora` derrière `Malen` ; fait souffler des titulaires avant la C1 (`04/12` contre Bologne), ce qui garde son équipe fraîche mais moins automatisée."),
    "paulo_fonseca": ("Paulo Fonseca", "Sporting CP", "`08/12/2026`", "Arrivé début novembre au Sporting ; son `4-3-3` presse haut et s'appuie sur `Inácio` à la relance. Plus de `3` matchs à la tête de l'équipe : effet « nouveau coach » absorbé."),
    "massimiliano_allegri": ("Massimiliano Allegri", "Napoli", "`08/12/2026`", "Hésite entre `Anguissa` et `De Bruyne` au milieu (presse) ; sans `Meret`, `Buongiorno` ni `Lobotka`, il doit recomposer son axe et sa relance. Son équipe est à `4` points et un échec l'éliminerait."),
    "ivan_leko": ("Ivan Leko", "Club Brugge", "`08/12/2026`", "A déclaré lui-même l'état de crise après `3` défaites de suite et l'élimination en Coupe : « Je n'en ai pas bien dormi » (presse du `07/12`). Son équipe reste pourtant la plus performante à l'extérieur européen du pack côté visiteurs."),
    "okan_buruk": ("Okan Buruk", "Galatasaray", "`08/12/2026`", "Invaincu sur `10` matchs toutes compétitions et vainqueur de ses `3` derniers matchs européens, mais avec un surrégime de finition marqué ; doit réorganiser son attaque sans `Osimhen` ni `Leão`."),
    "giovanni_van_bronckhorst": ("Giovanni van Bronckhorst", "Feyenoord", "`08/12/2026`", "En crise (`9` matchs sans victoire) et sous pression publique, gardé par le club selon Yahoo (`07/12`). Aligne une charnière inédite faute de `4` défenseurs blessés."),
}


def ensure_journal(content: str, entry: str) -> str:
    return content.rstrip("\n") + "\n" + entry + "\n" if entry not in content else content


def write_team(path: Path, entry: str) -> None:
    if path.exists():
        text = path.read_text(encoding="utf-8")
        if entry.strip().splitlines()[0] not in text:
            path.write_text(ensure_journal(text, entry), encoding="utf-8", newline="\n")
    else:
        raise FileNotFoundError(path)


def create_actor(path: Path, name: str, category: str, context: str, entry: str, date: str) -> None:
    if path.exists():
        text = path.read_text(encoding="utf-8")
        if entry.strip().splitlines()[0] not in text:
            path.write_text(ensure_journal(text, entry), encoding="utf-8", newline="\n")
        return
    content = (
        f"# {name} — {category}\n\n"
        f"- **Contexte actuel** : {context} *(mis à jour le `2026-12-08`)*\n\n"
        "## Traits durables observés\n"
        "- *(à compléter sur plusieurs matchs : un seul cas ne prouve rien)*\n\n"
        "## Tendances temporaires (à re-vérifier avant chaque match)\n"
        "- *(forme du moment, à recontrôler)*\n\n"
        "## Journal des matchs marquants\n"
        f"- **`{date}`** : {entry}\n"
    )
    path.write_text(content, encoding="utf-8", newline="\n")


count_appended = 0
for (folder, name), entry in APPEND.items():
    p = ACT / folder / f"{name}.md"
    write_team(p, entry)
    count_appended += 1

count_created = 0
for (folder, name), content in NEW.items():
    p = ACT / folder / f"{name}.md"
    if not p.exists():
        p.write_text(content, encoding="utf-8", newline="\n")
        count_created += 1
    else:
        last_line = content.strip().splitlines()[-1]
        write_team(p, last_line)

for name, (label, country, facts) in REFEREES.items():
    create_actor(
        ACT / "arbitres" / f"{name}.md", label, "Arbitre",
        f"{country} · arbitre international",
        f"Ligue des Champions, {facts}.",
        DATE,
    )

for name, (label, club, date, facts) in PLAYERS.items():
    create_actor(
        ACT / "joueurs" / f"{name}.md", label, "Joueur",
        f"{club}",
        facts,
        date,
    )

for name, (label, club, date, facts) in COACHES.items():
    create_actor(
        ACT / "entraineurs" / f"{name}.md", label, "Entraîneur",
        f"{club}",
        facts,
        date,
    )

print(f"equipes mises a jour : {count_appended} | equipes creees : {count_created} | arbitres : {len(REFEREES)} | joueurs : {len(PLAYERS)} | entraineurs : {len(COACHES)}")
