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
                "title": "Gay-World-News der Woche mit RAWR Update",
                "description": "Alex und Jonas mit den Gay-World-News der Woche, lebhaft und schnell: London, Japan, RAWR-Update, Spanien und Deutschland, Kultur und Kurz gemeldet.",
                "pub_date": "Thu, 10 Dec 2026 04:30:10 GMT",
                "duration_secs": 427,
                "bytes": 6862974,
                "audio_file": "gay-world-news-der-woche-mit-rawr-update-2026-12-10.mp3",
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
                "title": "Gay World News of the Week with RAWR Update",
                "description": "Alex and Jonas with the Gay World News of the week in English, lively and fast: London, Japan, RAWR update, Spain and Germany, culture and in brief.",
                "pub_date": "Thu, 10 Dec 2026 04:39:45 GMT",
                "duration_secs": 414,
                "bytes": 6646014,
                "audio_file": "gay-world-news-of-the-week-with-rawr-update-2026-12-10.mp3",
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
                "title": "Gay World News de la Semana con RAWR Update",
                "description": "Alex y Jonas con las Gay World News de la semana en español, animado y rápido: Londres, Japón, actualización de RAWR, España y Alemania, cultura y en breve.",
                "pub_date": "Thu, 10 Dec 2026 04:53:16 GMT",
                "duration_secs": 423,
                "bytes": 6801150,
                "audio_file": "gay-world-news-de-la-semana-con-rawr-update-2026-12-10.mp3",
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
      <itunes:author>{esc(AUTHOR)}</itunes:author>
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
