from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent

AUTHOR = "Avocet"
SITENAME = "Avocet"
SITETITLE = "Avocet"
SITESUBTITLE = "A minimalist Pelican theme"
SITEDESCRIPTION = "A small example site used to develop and review the Avocet theme."

SITEURL = "http://localhost:8000"
RELATIVE_URLS = False

THEME = str(HERE.parent)
PATH = str(HERE / "content")
OUTPUT_PATH = str(HERE / "output")
CACHE_CONTENT = False

TIMEZONE = "Europe/Berlin"
DEFAULT_LANG = "en"
DEFAULT_PAGINATION = 3

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.toc": {"permalink": True},
    },
    "extensions": [
        "markdown.extensions.codehilite",
        "markdown.extensions.extra",
        "markdown.extensions.meta",
        "markdown.extensions.toc",
    ],
    "output_format": "html5",
}

STATIC_PATHS = ["images"]

FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
TRANSLATION_FEED_ATOM = None
FEED_MAX_ITEMS = 20

LINKS = (("Pelican", "https://getpelican.com"),)

SOCIAL = (
    ("github", "https://github.com/stefanjenkner/avocet/"),
    ("rss", "/feeds/all.atom.xml"),
)

SITELOGO = "/images/logo.svg"
FAVICON = "/images/logo.svg"

DISPLAY_PAGES_ON_MENU = True
PAGES_SORT_ATTRIBUTE = "title"

# 404.html is a direct template; without listing it, Pelican does not render it.
DIRECT_TEMPLATES = ["index", "tags", "categories", "authors", "archives", "404"]

COPYRIGHT_YEAR = datetime.now().year
COPYRIGHT_HOLDER = "Avocet example site"
