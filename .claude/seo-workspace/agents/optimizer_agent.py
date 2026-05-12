"""Sub-Agent 3: On-Page & Technical SEO Optimizer.

Chức năng: Đọc articles/site info → build prompt audit cho Claude Code.
Output: output/prompts/optimizer_input.md
"""
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import ARTICLES_DIR, BRIEFS_DIR, OUTPUT_DIR, PROMPTS_DIR, STANDARDS_DIR
from prompts.optimizer_prompt import OPTIMIZER_SYSTEM_PROMPT
from tools.file_tools import list_files, load_file, save_markdown


class OptimizerAgent:
    """Sub-Agent 3: Build optimizer prompt cho Claude Code."""

    name = "Sub-Agent 3: Optimizer"

    def run(self, domain: str, site_info: str = "") -> dict:
        print(f"\n{'='*60}")
        print(f"[{self.name}] Chuẩn bị dữ liệu audit: {domain}")

        # Gather content to audit
        article_files = list_files(ARTICLES_DIR, "*.md")
        brief_files = list_files(BRIEFS_DIR, "*.md")

        # Load standards
        on_page_std = load_file(STANDARDS_DIR / "on-page-seo-standards.md")
        technical_std = load_file(STANDARDS_DIR / "technical-seo-checklist.md")

        # Load articles content (max 3)
        articles_content = ""
        source_files = article_files[:3] if article_files else brief_files[:3]
        for f in source_files:
            content = load_file(f)[:2500]
            articles_content += f"\n### File: {f.name}\n{content}\n"

        if not articles_content:
            articles_content = "(Chưa có bài viết — audit dựa trên best practices)"

        prompt = self._build_prompt(domain, site_info, articles_content, on_page_std, technical_std)
        prompt_path = PROMPTS_DIR / "optimizer_input.md"
        save_markdown(prompt, prompt_path)

        print(f"\n[{self.name}] Prompt sẵn sàng!")
        print(f"  Prompt : output/prompts/optimizer_input.md")
        print(f"\n  --> Nói với Claude Code:")
        print(f'      "Đọc và xử lý output/prompts/optimizer_input.md"')

        return {"prompt_file": str(prompt_path)}

    def _build_prompt(self, domain, site_info, articles_content, on_page_std, technical_std) -> str:
        return f"""{OPTIMIZER_SYSTEM_PROMPT}

---

## INPUT DATA — Ngày {datetime.now().strftime('%Y-%m-%d')}

**Domain**: {domain}

### Thông tin site (nếu có):
{site_info if site_info else "Không có crawl data — audit theo best practices và đưa ra checklist đầy đủ."}

### Nội dung bài viết cần audit:
{articles_content}

### On-Page SEO Standards:
{on_page_std[:2500]}

### Technical SEO Checklist:
{technical_std[:2500]}

---

## NHIỆM VỤ

**Phase 1:** Technical SEO Audit cho domain `{domain}`.
**Phase 2:** On-Page Audit cho từng bài viết ở trên (chấm điểm X/100, liệt kê CRITICAL/WARNING issues).
**Phase 3:** Top 5 Quick Wins (mỗi win < 30 phút thực hiện).

Lưu kết quả vào:
- `output/audit_report.md` (báo cáo đầy đủ)
- `output/quick_wins.json` (danh sách quick wins dạng JSON)
"""
