# subjects/management/commands/seed_data/__init__.py
from .domain1_heritage import HERITAGE_PAGES
from .domain2_language import LANGUAGE_PAGES
from .domain3_cosmology import COSMOLOGY_PAGES
from .domain4_geopolitics import GEOPOLITICS_PAGES
from .domain5_diaspora import DIASPORA_PAGES

ENRICHED_PAGES = {}
for group in (
    HERITAGE_PAGES,
    LANGUAGE_PAGES,
    COSMOLOGY_PAGES,
    GEOPOLITICS_PAGES,
    DIASPORA_PAGES,
):
    ENRICHED_PAGES.update(group)