"""Wrapper functions around scripts/serpapi_helpers.py — used by sub-agents."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.serpapi_helpers import (
    prepare_keyword_research,
    prepare_serp_analysis,
    prepare_rank_tracker,
    prepare_algorithm_monitor,
    get_competitor_pages,
)


def fetch_keyword_research_data(seed_keyword: str, market: str = "vn") -> dict:
    """Autocomplete + trends + related queries cho seed keyword."""
    return prepare_keyword_research(seed_keyword, market=market)


def fetch_serp_data(keyword: str, market: str = "vn") -> dict:
    """SERP top 10 + features cho keyword."""
    return prepare_serp_analysis(keyword, market=market)


def fetch_competitor_pages(domain: str, limit: int = 15) -> list:
    """Indexed pages của competitor domain."""
    return get_competitor_pages(domain, limit=limit)


def fetch_rank_data(keywords: list, domain: str, market: str = "vn") -> list:
    """Ranking positions cho danh sách keywords."""
    return prepare_rank_tracker(keywords, domain, market=market)


def fetch_algorithm_data(keywords: list, niche: str, market: str = "VN") -> dict:
    """Trend anomalies + algorithm update news."""
    return prepare_algorithm_monitor(keywords, niche, market=market)
