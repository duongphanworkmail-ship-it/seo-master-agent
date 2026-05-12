"""Master Agent — điều phối toàn bộ SEO pipeline.

Không gọi AI trực tiếp. Chạy tuần tự 5 sub-agents để thu thập data + build prompts,
sau đó in hướng dẫn để Claude Code xử lý từng bước.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from .architect_agent import ArchitectAgent
from .monitor_agent import MonitorAgent
from .optimizer_agent import OptimizerAgent
from .researcher_agent import ResearcherAgent
from .writer_agent import WriterAgent


class MasterAgent:
    """Orchestrator: chạy 5 sub-agents, build tất cả prompts, in hướng dẫn cho Claude Code."""

    def __init__(self):
        self.researcher = ResearcherAgent()
        self.architect = ArchitectAgent()
        self.writer = WriterAgent()
        self.optimizer = OptimizerAgent()
        self.monitor = MonitorAgent()

    def run_full_pipeline(
        self,
        niche: str,
        seed_keywords: list,
        domain: str,
        competitor_urls: list | None = None,
        market: str = "vn",
        write_articles: bool = True,
    ) -> dict:
        print(f"\n{'#'*60}")
        print(f"# SEO MASTER AGENT — Full Pipeline (Data Collection)")
        print(f"# Niche  : {niche}")
        print(f"# Domain : {domain}")
        print(f"{'#'*60}\n")

        results: dict = {}
        errors: list = []

        steps = [
            ("Phase 1/5 — Keyword Research",   lambda: self.researcher.run(seed_keywords, niche, competitor_urls, market)),
            ("Phase 2/5 — Content Architecture", lambda: self.architect.run(niche)),
            ("Phase 3/5 — Content Writing",     lambda: self.writer.run_all() if write_articles else {"skipped": True}),
            ("Phase 4/5 — Optimization",        lambda: self.optimizer.run(domain)),
            ("Phase 5/5 — Monitoring",          lambda: self.monitor.run(domain, seed_keywords, market)),
        ]

        for label, fn in steps:
            print(f"\n[{label}]")
            try:
                results[label] = fn()
            except Exception as exc:
                print(f"  [ERROR] {exc}")
                errors.append(f"{label}: {exc}")
                results[label] = {"error": str(exc)}

        self._print_final_instructions(niche, domain, errors)
        return {"results": results, "errors": errors}

    def _print_final_instructions(self, niche: str, domain: str, errors: list) -> None:
        print(f"\n{'#'*60}")
        print("# DATA COLLECTION HOÀN THÀNH")
        print(f"# Errors: {len(errors)}")
        print(f"{'#'*60}")
        print("""
Tất cả dữ liệu đã được thu thập. Bây giờ yêu cầu Claude Code xử lý từng bước:

BƯỚC 1 — Keyword Research:
  "Đọc và xử lý output/prompts/researcher_input.md"

BƯỚC 2 — Content Architecture:
  "Đọc và xử lý output/prompts/architect_input.md"

BƯỚC 3 — Viết bài (cho từng brief):
  "Xử lý tất cả writer_input_*.md trong output/prompts/"

BƯỚC 4 — SEO Audit:
  "Đọc và xử lý output/prompts/optimizer_input.md"

BƯỚC 5 — Monitoring Report:
  "Đọc và xử lý output/prompts/monitor_input.md"
""")

    # Convenience shortcuts
    def run_research_only(self, niche, seed_keywords, market="vn"):
        return self.researcher.run(seed_keywords, niche, market=market)

    def run_architect_only(self, seed_topic):
        return self.architect.run(seed_topic)

    def run_write_only(self, brief_path=None):
        return self.writer.run_single(brief_path) if brief_path else self.writer.run_all()

    def run_optimize_only(self, domain):
        return self.optimizer.run(domain)

    def run_monitor_only(self, domain, keywords, market="vn", report_type="weekly"):
        return self.monitor.run(domain, keywords, market, report_type)
