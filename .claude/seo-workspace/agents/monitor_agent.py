"""Sub-Agent 4: Performance Monitor & Analyst.

Chức năng: Fetch ranking data từ SerpAPI → build prompt báo cáo cho Claude Code.
Output: output/prompts/monitor_input.md  +  output/rank_data.json
"""
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import OUTPUT_DIR, PROMPTS_DIR
from prompts.monitor_prompt import MONITOR_SYSTEM_PROMPT
from tools.file_tools import load_json, save_json, save_markdown
from tools.serpapi_tools import fetch_algorithm_data, fetch_rank_data

_ALERT_THRESHOLD = 5


class MonitorAgent:
    """Sub-Agent 4: Fetch rank data → build monitor prompt cho Claude Code."""

    name = "Sub-Agent 4: Monitor"

    def run(
        self,
        domain: str,
        keywords: list,
        market: str = "vn",
        report_type: str = "weekly",
        previous_rankings: dict | None = None,
    ) -> dict:
        print(f"\n{'='*60}")
        print(f"[{self.name}] Thu thập dữ liệu monitoring: {domain}")
        print(f"  Keywords  : {keywords[:5]} {'...' if len(keywords) > 5 else ''}")

        # Fetch current rankings
        ranking_data: list = []
        print("  → Kiểm tra ranking...")
        try:
            ranking_data = fetch_rank_data(keywords, domain, market=market)
        except Exception as exc:
            print(f"  [WARNING] Rank check lỗi: {exc}")
            ranking_data = [{"keyword": kw, "position": None, "error": str(exc)} for kw in keywords]

        # Fetch algorithm data
        algo_data: dict = {}
        print("  → Kiểm tra algorithm updates...")
        try:
            algo_data = fetch_algorithm_data(keywords[:5], domain, market=market.upper())
        except Exception as exc:
            print(f"  [WARNING] Algorithm check lỗi: {exc}")
            algo_data = {"error": str(exc)}

        # Detect alerts vs previous
        alerts: list = []
        if previous_rankings:
            for item in ranking_data:
                kw = item.get("keyword")
                curr = item.get("position")
                prev = previous_rankings.get(kw)
                if curr and prev:
                    delta = int(prev) - int(curr)
                    if delta < -_ALERT_THRESHOLD:
                        alerts.append({
                            "keyword": kw, "prev": prev, "current": curr,
                            "delta": delta,
                            "severity": "CRITICAL" if delta < -10 else "ALERT",
                        })

        # Save raw data
        raw_data = {
            "domain": domain,
            "market": market,
            "collected_at": datetime.now().isoformat(),
            "rankings": ranking_data,
            "algorithm_data": algo_data,
            "alerts_detected": alerts,
        }
        save_json(raw_data, OUTPUT_DIR / "rank_data.json")

        # Build prompt
        prompt = self._build_prompt(domain, market, report_type, ranking_data, previous_rankings, alerts, algo_data)
        prompt_path = PROMPTS_DIR / "monitor_input.md"
        save_markdown(prompt, prompt_path)

        print(f"\n[{self.name}] Dữ liệu sẵn sàng!")
        print(f"  Raw data : output/rank_data.json")
        print(f"  Prompt   : output/prompts/monitor_input.md")
        if alerts:
            print(f"  [!] {len(alerts)} alerts phát hiện — xem trong prompt")
        print(f"\n  --> Nói với Claude Code:")
        print(f'      "Đọc và xử lý output/prompts/monitor_input.md"')

        return {"data_file": str(OUTPUT_DIR / "rank_data.json"),
                "prompt_file": str(prompt_path), "alerts": alerts}

    def _build_prompt(self, domain, market, report_type, ranking_data, previous_rankings, alerts, algo_data) -> str:
        return f"""{MONITOR_SYSTEM_PROMPT}

---

## INPUT DATA — Ngày {datetime.now().strftime('%Y-%m-%d')}

**Domain**: {domain}
**Market**: {market.upper()}
**Report type**: {report_type}

### Ranking Data hiện tại:
```json
{json.dumps(ranking_data, ensure_ascii=False, indent=2)[:4000]}
```

### Ranking kỳ trước:
```json
{json.dumps(previous_rankings, ensure_ascii=False, indent=2)[:1000] if previous_rankings else '"Không có dữ liệu kỳ trước"'}
```

### Alerts phát hiện tự động:
```json
{json.dumps(alerts, ensure_ascii=False, indent=2) if alerts else '"Không có alerts"'}
```

### Algorithm Update Data:
```json
{json.dumps(algo_data, ensure_ascii=False, indent=2)[:3000]}
```

---

## NHIỆM VỤ

Tạo SEO Performance Report ({report_type}) đầy đủ bằng tiếng Việt.
Bao gồm: executive summary, ranking overview, alerts, opportunities, action plan.

Lưu kết quả vào:
- `output/reports/{report_type}_{datetime.now().strftime('%Y%m%d')}.md`
- `output/alerts.json` (chỉ phần alerts dạng JSON)
"""
