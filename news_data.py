# -*- coding: utf-8 -*-
"""Content for the 6 December 2026 world-news infographic.

Every item below is a real event that happened, or was first reported, on
Sunday 6 December 2026 (any time zone). Text is a safe short paraphrase of what
multiple outlets reported; nothing here is invented. Primary research source:
the make.fun news edition for the day, https://news.make.fun/2026-12-06
(JSON: /api/news/editions/2026-12-06), which cites the underlying outlets
(Al Jazeera, Times of India, AP, Reuters, BBC, CNA, ABC, AFP...).

Fields per story:
  region   short region label shown on the card
  place    the dateline place (small caps kicker)
  cat      category key -> colour + icon palette
  icon     glyph key for icons.draw_icon()
  headline card headline (may wrap to 2-3 lines)
  detail   one support line (may wrap to 2 lines)

`tier` in the layout decides size; LEADS are the three big cards.
"""

DATE_EYEBROW = "SUNDAY"
DATE_MAIN = "6 December 2026"
KICKER = "THE WORLD IN ONE IMAGE"
SUBHEAD = ("The day\u2019s news from six continents, in one picture \u2014 "
           "as first reported on Sunday 6 December 2026.")

# The three lead stories (big cards, top row).
LEADS = [
    dict(
        region="MIDDLE EAST", place="HORMUZ", cat="conflict", icon="tanker",
        headline="Five oil tankers ablaze in the Strait of Hormuz",
        detail="IRGC says the tankers burned after blasts; oil traffic is far below pre-war levels.",
    ),
    dict(
        region="ASIA", place="CHINA", cat="security", icon="satellite",
        headline="US calls China\u2019s space-weapon test \u2018brazen\u2019",
        detail="A satellite fired at a missile in a test, a US admiral says \u2014 lifting the veil on space warfare.",
    ),
    dict(
        region="EUROPE", place="AZORES", cat="disaster", icon="flood",
        headline="Floods sweep cars through Azores streets",
        detail="Torrential rain swamps S\u00e3o Miguel; at least five hurt, dozens left homeless.",
    ),
]

# Six supporting cards (two rows of three).
CARDS = [
    dict(
        region="AMERICAS", place="VENEZUELA", cat="politics", icon="car",
        headline="Machado convoy stoned in Venezuela",
        detail="Chavistas attack her pilgrimage cars; nobody hurt, she says.",
    ),
    dict(
        region="AFRICA", place="THE GAMBIA", cat="election", icon="marbles",
        headline="Gambia votes with marbles; result due",
        detail="Adama Barrow seeks a third term; polls put him ahead.",
    ),
    dict(
        region="ASIA", place="INDIA", cat="politics", icon="quota",
        headline="India: seven states ratify women\u2019s quota",
        detail="The 132nd Amendment nears the 14-state bar for 33% of seats.",
    ),
    dict(
        region="OCEANIA", place="AUSTRALIA", cat="climate", icon="heat",
        headline="Australia bakes above 40\u00b0C",
        detail="Sydney swelters in its first big heatwave; total fire bans in NSW.",
    ),
    dict(
        region="AFRICA", place="NIGERIA", cat="conflict", icon="warning",
        headline="Nigeria: 30+ killed in Plateau attacks",
        detail="Armed men burn villages and churches, a youth group says.",
    ),
    dict(
        region="WORLD", place="TECHNOLOGY", cat="tech", icon="lock",
        headline="AI models find internet encryption flaws",
        detail="OpenAI and Anthropic say unreleased models found old weaknesses.",
    ),
]

# One-line ticker of further dated events (adds breadth without crowding cards).
TICKER = [
    "F1: Hadjar takes pole in Abu Dhabi finale",
    "Pentagon flags $58.3bn munitions gap",
    "Georgia beats Texas for SEC title",
    "UN: 75 states seek control of AI weapons",
    "Beirut: Hezbollah protests, day five",
    "Modi to Ottawa as India\u2013Canada deal nears",
]

SOURCES = ("Sources: Al Jazeera \u00b7 AP \u00b7 Reuters \u00b7 BBC \u00b7 Times of India \u00b7 "
           "CNA \u00b7 ABC \u00b7 AFP")
FOOTNOTE = "All events reported Sunday 6 December 2026 (any time zone)."
