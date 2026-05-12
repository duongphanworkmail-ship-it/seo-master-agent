"""Sub-Agent 2: Content Architect.

Chức năng: Đọc keyword strategy → build prompt topical map + content briefs cho Claude Code.
Output: output/prompts/architect_input.md
"""
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import OUTPUT_DIR, PROMPTS_DIR, STANDARDS_DIR
from prompts.architect_prompt import ARCHITECT_SYSTEM_PROMPT
from tools.file_tools import load_file, load_json, save_markdown


class ArchitectAgent:
    """Sub-Agent 2: Đọc keyword strategy → build architect prompt cho Claude Code."""

    name = "Sub-Agent 2: Architect"

    def run(self, seed_topic: str) -> dict:
        print(f"\n{'='*60}")
        print(f"[{self.name}] Chuẩn bị dữ liệu kiến trúc nội dung...")
        print(f"  Seed topic: {seed_topic}")

        # Load existing data
        keyword_strategy_md = load_file(OUTPUT_DIR / "keyword_strategy.md")
        if not keyword_strategy_md:
            keyword_strategy_md = "(Chưa có keyword strategy — hãy chạy Sub-Agent 1 trước)"
            print("  [WARNING] Không tìm thấy output/keyword_strategy.md")

        standards_topical = load_file(STANDARDS_DIR / "topical-authority-standards.md")
        standards_content = load_file(STANDARDS_DIR / "content-seo-standards.md")

        prompt = self._build_prompt(seed_topic, keyword_strategy_md, standards_topical, standards_content)
        prompt_path = PROMPTS_DIR / "architect_input.md"
        save_markdown(prompt, prompt_path)

        print(f"\n[{self.name}] Prompt sẵn sàng!")
        print(f"  Prompt : output/prompts/architect_input.md")
        print(f"\n  --> Nói với Claude Code:")
        print(f'      "Đọc và xử lý output/prompts/architect_input.md"')

        return {"prompt_file": str(prompt_path)}

    def _build_prompt(self, seed_topic, keyword_strategy_md, standards_topical, standards_content) -> str:
        return f"""{ARCHITECT_SYSTEM_PROMPT}

---

## INPUT DATA — Ngày {datetime.now().strftime('%Y-%m-%d')}

**Seed Topic**: {seed_topic}

### Keyword Strategy (từ Sub-Agent 1):
{keyword_strategy_md[:6000]}

### Tiêu chuẩn Topical Authority:
{standards_topical[:2000]}

### Tiêu chuẩn Content SEO:
{standards_content[:1500]}

---

## NHIỆM VỤ

**Phase 1:** Xây dựng Topical Map 3 cấp + Topic Cluster maps.
Lưu kết quả vào: `output/topical_map.md`

**Phase 2:** Tạo Content Brief cho mỗi Pillar Page + top 5 Cluster Pages.
Lưu mỗi brief riêng vào: `output/briefs/[keyword-slug].md`
Dùng separator `---BRIEF: [slug]---` để phân tách các briefs trong response.
"""
