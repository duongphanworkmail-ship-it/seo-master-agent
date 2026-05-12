"""Sub-Agent 1: Keyword & Market Researcher.

Chức năng: Thu thập dữ liệu SerpAPI và build prompt sẵn sàng cho Claude Code xử lý.
Output: output/prompts/researcher_input.md  +  output/research_data.json
"""
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import OUTPUT_DIR, PROMPTS_DIR, STANDARDS_DIR
from prompts.researcher_prompt import RESEARCHER_SYSTEM_PROMPT
from tools.file_tools import save_json, save_markdown
from tools.serpapi_tools import (
    fetch_competitor_pages,
    fetch_keyword_research_data,
    fetch_serp_data,
)

_MAX_JSON_CHARS = 5000


class ResearcherAgent:
    """Sub-Agent 1: Fetch SerpAPI data → build researcher prompt cho Claude Code."""

    name = "Sub-Agent 1: Researcher"

    def run(
        self,
        seed_keywords: list,
        niche: str,
        competitor_urls: list | None = None,
        market: str = "vn",
    ) -> dict:
        print(f"\n{'='*60}")
        print(f"[{self.name}] Thu thập dữ liệu...")
        print(f"  Niche    : {niche}")
        print(f"  Keywords : {seed_keywords}")
        print(f"  Market   : {market.upper()}")

        keyword_data: dict = {}
        serp_data: dict = {}
        competitor_data: list = []

        for kw in seed_keywords[:3]:
            print(f"  → Keyword expand : {kw}")
            try:
                keyword_data[kw] = fetch_keyword_research_data(kw, market)
            except Exception as exc:
                print(f"    [WARNING] {exc}")
                keyword_data[kw] = {"error": str(exc), "seed": kw}

            print(f"  → SERP fetch     : {kw}")
            try:
                serp_data[kw] = fetch_serp_data(kw, market)
            except Exception as exc:
                print(f"    [WARNING] {exc}")
                serp_data[kw] = {"error": str(exc), "keyword": kw}

        if competitor_urls:
            for url in competitor_urls[:3]:
                domain = url.replace("https://", "").replace("http://", "").split("/")[0]
                print(f"  → Competitor     : {domain}")
                try:
                    competitor_data.extend(fetch_competitor_pages(domain, limit=15))
                except Exception as exc:
                    print(f"    [WARNING] {exc}")

        # Save raw data
        raw_data = {
            "niche": niche,
            "seed_keywords": seed_keywords,
            "market": market,
            "collected_at": datetime.now().isoformat(),
            "keyword_research": keyword_data,
            "serp_data": serp_data,
            "competitor_data": competitor_data,
        }
        save_json(raw_data, OUTPUT_DIR / "research_data.json")

        # Build self-contained prompt for Claude Code
        prompt = self._build_prompt(niche, seed_keywords, market, keyword_data, serp_data, competitor_data)
        prompt_path = PROMPTS_DIR / "researcher_input.md"
        save_markdown(prompt, prompt_path)

        print(f"\n[{self.name}] Dữ liệu sẵn sàng!")
        print(f"  Raw data : output/research_data.json")
        print(f"  Prompt   : output/prompts/researcher_input.md")
        print(f"\n  --> Nói với Claude Code:")
        print(f'      "Đọc và xử lý output/prompts/researcher_input.md"')

        return {"data_file": str(OUTPUT_DIR / "research_data.json"),
                "prompt_file": str(prompt_path)}

    def _build_prompt(self, niche, seed_keywords, market, keyword_data, serp_data, competitor_data) -> str:
        kw_json = json.dumps(keyword_data, ensure_ascii=False, indent=2)[:_MAX_JSON_CHARS]
        serp_json = json.dumps(serp_data, ensure_ascii=False, indent=2)[:_MAX_JSON_CHARS]
        comp_json = json.dumps(competitor_data[:25], ensure_ascii=False, indent=2)[:2000]

        return f"""{RESEARCHER_SYSTEM_PROMPT}

---

## INPUT DATA — Ngày {datetime.now().strftime('%Y-%m-%d')}

**Niche**: {niche}
**Seed Keywords**: {', '.join(seed_keywords)}
**Market**: {market.upper()}

### Keyword Research Data (SerpAPI Autocomplete + Trends):
```json
{kw_json}
```

### SERP Data (Top 10 + Features):
```json
{serp_json}
```

### Competitor Pages:
```json
{comp_json}
```

---

## NHIỆM VỤ

Phân tích toàn bộ dữ liệu trên và tạo **Keyword Strategy Report** hoàn chỉnh bằng tiếng Việt.
Sau khi hoàn thành, lưu kết quả vào: `output/keyword_strategy.md`
"""
