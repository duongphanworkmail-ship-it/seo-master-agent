"""Global configuration — loads .env and exposes path constants."""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).parent
sys.path.insert(0, str(BASE_DIR))

load_dotenv(BASE_DIR / ".env")

SERPAPI_KEY: str = os.getenv("SERPAPI_KEY", "")

OUTPUT_DIR    = BASE_DIR / "output"
BRIEFS_DIR    = OUTPUT_DIR / "briefs"
ARTICLES_DIR  = OUTPUT_DIR / "articles"
REPORTS_DIR   = OUTPUT_DIR / "reports"
PROMPTS_DIR   = OUTPUT_DIR / "prompts"
STANDARDS_DIR = BASE_DIR / "standards"
SKILLS_DIR    = BASE_DIR / "skills"


def validate_env() -> bool:
    if not SERPAPI_KEY:
        print(f"[WARNING] Thiếu SERPAPI_KEY trong .env")
        print(f"  → Thêm SERPAPI_KEY vào: {BASE_DIR / '.env'}")
        return False
    return True
