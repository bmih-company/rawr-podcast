# Gay World News – GitHub Pages

Repo: `bmih-company/rawr-podcast` (https://github.com/bmih-company/rawr-podcast)
Stand: 10.12.2026, Repo leer (geprüft), noch kein GitHub-Connect, noch keine Pages.

## Ziel-URLs nach dem Push + Pages aktivieren

- DE-Feed: https://bmih-company.github.io/rawr-podcast/feed-de.xml
- EN-Feed: https://bmih-company.github.io/rawr-podcast/feed-en.xml
- ES-Feed: https://bmih-company.github.io/rawr-podcast/feed-es.xml
- Cover: https://bmih-company.github.io/rawr-podcast/cover.png

## Inhalt dieses Ordners (alles in Repo-Root pushen)

- `feed-de.xml`, `feed-en.xml`, `feed-es.xml` – mit Autor RAWR Magazin,
  E-Mail magazin@rawr.dating, Enclosures + Cover auf die GitHub-Pages-URLs oben.
- `cover.png` – RAWR-Cover 3000×3000.
- 3× MP3 (Folgen vom 10.12.2026, DE/EN/ES).
- `build_feeds.py` – Generator, BASE_URL =
  https://bmih-company.github.io/rawr-podcast. Neue Folge: Episode in
  EPISODES ergänzen, Skript laufen lassen, XML + neue MP3 pushen.
- `.nojekyll` – Pages soll die Dateien unverändert ausliefern.

## Einrichten (einmalig)

1. GitHub in Muse verbinden.
2. Repo `bmih-company/rawr-podcast` für die Muse GitHub App freigeben.
3. Alle Dateien aus diesem Ordner in den `main`-Branch pushen.
4. GitHub: Settings → Pages → Deploy from a branch → `main` / `/ (root)`.
5. Die drei Feed-URLs oben öffentlich prüfen (müssen ohne Login laden,
   XML wohlgeformt, MP3-Enclosures erreichbar).
6. Feeds bei Spotify for Creators einreichen:
   https://creators.spotify.com/dash/submit – je eine Show pro Sprache.
   Bestätigung geht an magazin@rawr.dating.

## Danach (wöchentlich, automatisch)

Der Donnerstags-Lauf produziert DE/EN/ES, aktualisiert die Feeds per
`build_feeds.py` und pusht XML + neue MP3 ins Repo. Kein manuelles
Hochladen mehr. Cron `weekly-gay-world-podcast` muss dafür noch auf
GitHub Pages umgestellt werden (bisher muse.ai-Feeds).

## Verworfene Wege (10.12.2026)

- Cloudflare R2: mehrere API-Token abgelehnt (401, dann 400), Ben hat den
  Token-Weg abgebrochen.
- VPS per SSH: Ben lehnt VPS-Zugang ab.
- Manuelles ZIP-Hochladen jede Woche: Ben lehnt ab – muss automatisiert laufen.
