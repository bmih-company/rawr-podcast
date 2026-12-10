#!/usr/bin/env python3
"""Build the three Gay World News RSS feeds with author + owner email.

Spotify for Creators rejected the muse.ai feeds because author and email
were missing from the RSS. These feeds carry them in every field Spotify
checks: <managingEditor>, <itunes:author>, <itunes:owner> (name + email)
and <copyright>.

Hosting: GitHub Pages, repo bmih-company/rawr-podcast. Put the three XML
files, cover.png and the MP3s in the repo root, enable Pages (Settings >
Pages > Deploy from a branch, main), then submit each XML
URL once at https://creators.spotify.com/dash/submit . New weekly episodes
are added by re-running this script with the new episode data and
re-deploying the XML files plus the new MP3.

IMPORTANT (fixed 10.12.2026): the MP3s MUST be self-hosted under BASE_URL.
The muse.ai media URLs used originally return HTTP 403 for anonymous
requests (checked 10.12.2026, incl. browser and Spotify user-agents), so
Spotify's crawler could not fetch the audio from them. Enclosures now
point to BASE_URL/<audio_file>, i.e. the MP3 copies in this folder.

Config is at the top. Run: python3 build_feeds.py
"""
import html
from datetime import datetime, timezone
from pathlib import Path

AUTHOR = "RAWR Magazin"
EMAIL = "magazin@rawr.dating"
# Base URL where feed XML, cover.png and (optionally) the MP3s are hosted.
# Change this to the real deployment URL before submitting to Spotify.
BASE_URL = "https://bmih-company.github.io/rawr-podcast"
COVER_URL = f"{BASE_URL}/cover.png"

OUT = Path(__file__).parent

EPISODES = {
    "de": {
        "feed_file": "feed-de.xml",
        "title": "Gay-World-News mit RAWR Update",
        "description": "Wöchentliche Gay-World-News mit Alex und Jonas, lebhaft und schnell, mit festem RAWR Update.",
        "language": "de-DE",
        "link": "https://rawr.dating/",
        "episodes": [
            {
                "title": "London kippt das Verbot – Trinidad & Tobago entkriminalisiert Homosexualität | Gay-World-News Folge 1",
                "description": "London kippt das Verbot: Der Privy Council entkriminalisiert einvernehmlichen Sex zwischen Männern in Trinidad und Tobago – Aktivist Jason Jones gewinnt nach fast zehn Jahren. Dazu: Japan erkennt erstmals eine im Ausland geschlossene Ehe zwischen zwei Frauen an, Spanien nach der Wahl – PP und Vox gegen das Trans-Gesetz, Deutschland: erster AfD-Ministerpräsident in Sachsen-Anhalt, und Kultur: La Bola Negra mit sieben Golden-Globe-Nominierungen. Plus RAWR Update: die neue RAWR-App ist seit 1. Dezember im App Store, der Barcelona-Start läuft. Alex und Jonas – lebhaft, schnell, ohne Blabla. Gay-World-News mit RAWR Update, jede Woche neu. Mehr: rawr.dating – Instagram: @rawr_dating",
                "pub_date": "Thu, 10 Dec 2026 04:30:10 GMT",
                "duration_secs": 427,
                "bytes": 6862974,
                "number": 1,
                "audio_file": "gay-world-news-der-woche-mit-rawr-update-2026-12-10.mp3",
                "cover_file": "gay-world-news-de-folge1-v4.png",
                "guid": "96c409cf-44c4-46f1-bb8d-36119387c01c",
            },
        ],
    },
    "en": {
        "feed_file": "feed-en.xml",
        "title": "Gay World News with RAWR Update",
        "description": "Weekly Gay World News with Alex and Jonas, lively and fast, with a fixed RAWR update.",
        "language": "en-US",
        "link": "https://rawr.dating/",
        "episodes": [
            {
                "title": "London Overturns the Ban – Trinidad & Tobago Decriminalises Homosexuality | Gay World News Episode 1",
                "description": "London overturns the ban: the Privy Council decriminalises consensual sex between men in Trinidad and Tobago – activist Jason Jones wins after almost a decade. Plus: Japan recognises a same-sex marriage for the first time, Spain after the election – PP and Vox target the trans law, Germany elects its first AfD state premier, and culture: La Bola Negra scores seven Golden Globe nominations. Plus the RAWR update: the new RAWR app is live in the App Store since 1 December, Barcelona launch under way. Alex and Jonas – lively, fast, no filler. Gay World News with RAWR Update, new every week. More: rawr.dating – Instagram: @rawr_dating",
                "pub_date": "Thu, 10 Dec 2026 04:39:45 GMT",
                "duration_secs": 414,
                "bytes": 6646014,
                "number": 1,
                "audio_file": "gay-world-news-of-the-week-with-rawr-update-2026-12-10.mp3",
                "cover_file": "gay-world-news-en-episode1-v4.png",
                "guid": "84660e6d-96c8-4a7c-9edb-508ad21291b7",
            },
        ],
    },
    "es": {
        "feed_file": "feed-es.xml",
        "title": "Gay World News con RAWR Update",
        "description": "Noticias semanales de Gay World con Alex y Jonas, animadas y rápidas, con actualización fija de RAWR.",
        "language": "es-ES",
        "link": "https://rawr.dating/",
        "episodes": [
            {
                "title": "Londres anula la prohibición – Trinidad y Tobago despenaliza la homosexualidad | Gay World News Episodio 1",
                "description": "Londres anula la prohibición: el Privy Council despenaliza el sexo consentido entre hombres en Trinidad y Tobago – el activista Jason Jones gana tras casi una década. Además: Japón reconoce por primera vez un matrimonio entre dos mujeres, España tras las elecciones – PP y Vox contra la ley trans, Alemania elige a su primer presidente regional de AfD, y cultura: La Bola Negra, siete nominaciones a los Globos de Oro. Y la actualización de RAWR: la nueva app de RAWR está en la App Store desde el 1 de diciembre, lanzamiento en Barcelona en marcha. Alex y Jonas – animados, rápidos, sin relleno. Gay World News con RAWR Update, nuevo cada semana. Más: rawr.dating – Instagram: @rawr_dating",
                "pub_date": "Thu, 10 Dec 2026 04:53:16 GMT",
                "duration_secs": 423,
                "bytes": 6801150,
                "number": 1,
                "audio_file": "gay-world-news-de-la-semana-con-rawr-update-2026-12-10.mp3",
                "cover_file": "gay-world-news-es-episodio1-v4.png",
                "guid": "3b1336f0-c07a-42a6-b6c6-d8bf976c7be3",
            },
        ],
    },
}


def fmt_duration(secs: int) -> str:
    return f"{secs // 3600}:{(secs % 3600) // 60:02d}:{secs % 60:02d}"


def build(lang: str, cfg: dict) -> str:
    esc = html.escape
    items = []
    for ep in cfg["episodes"]:
        items.append(f"""    <item>
      <title>{esc(ep["title"])}</title>
      <description>{esc(ep["description"])}</description>
      <pubDate>{ep["pub_date"]}</pubDate>
      <guid isPermaLink="false">{ep["guid"]}</guid>
      <enclosure url="{BASE_URL}/{ep["audio_file"]}" length="{ep["bytes"]}" type="audio/mpeg" />
      <itunes:duration>{fmt_duration(ep["duration_secs"])}</itunes:duration>
      <itunes:episodeType>full</itunes:episodeType>
      <itunes:episode>{ep["number"]}</itunes:episode>
      <itunes:author>{esc(AUTHOR)}</itunes:author>
      <itunes:image href="{BASE_URL}/{ep["cover_file"]}" />
    </item>""")
    items_xml = "\n".join(items)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{esc(cfg["title"])}</title>
    <description>{esc(cfg["description"])}</description>
    <link>{cfg["link"]}</link>
    <language>{cfg["language"]}</language>
    <managingEditor>{EMAIL} ({esc(AUTHOR)})</managingEditor>
    <copyright>© 2026 {esc(AUTHOR)}</copyright>
    <itunes:author>{esc(AUTHOR)}</itunes:author>
    <itunes:summary>{esc(cfg["description"])}</itunes:summary>
    <itunes:owner>
      <itunes:name>{esc(AUTHOR)}</itunes:name>
      <itunes:email>{EMAIL}</itunes:email>
    </itunes:owner>
    <itunes:image href="{COVER_URL}" />
    <itunes:category text="News" />
    <itunes:explicit>false</itunes:explicit>
    <itunes:type>episodic</itunes:type>
    <atom:link href="{BASE_URL}/{cfg["feed_file"]}" rel="self" type="application/rss+xml" />
{items_xml}
  </channel>
</rss>
"""


for lang, cfg in EPISODES.items():
    path = OUT / cfg["feed_file"]
    path.write_text(build(lang, cfg), encoding="utf-8")
    print("wrote", path)
