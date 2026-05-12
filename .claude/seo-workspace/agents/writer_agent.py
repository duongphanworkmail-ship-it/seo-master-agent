"""Sub-Agent 5: SEO Content Writer.

Chức năng: Đọc content brief → build prompt viết bài cho Claude Code.
Output: output/prompts/writer_input_[slug].md
"""
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import ARTICLES_DIR, BRIEFS_DIR, OUTPUT_DIR, PROMPTS_DIR, STANDARDS_DIR
from prompts.writer_prompt import WRITER_SYSTEM_PROMPT
from tools.file_tools import list_files, load_file, save_markdown


def _slug_from_path(p: Path) -> str:
    return p.stem


class WriterAgent:
    """Sub-Agent 5: Đọc brief → build writer prompt cho Claude Code."""

    name = "Sub-Agent 5: Content Writer"

    def run_single(self, brief_path: str | Path) -> dict:
        brief_path = Path(brief_path)
        print(f"\n{'='*60}")
        print(f"[{self.name}] Chuẩn bị prompt viết bài: {brief_path.name}")

        brief_content = load_file(brief_path)
        if not brief_content:
            print(f"  [ERROR] Không tìm thấy: {brief_path}")
            return {"error": str(brief_path)}

        standards = load_file(STANDARDS_DIR / "content-seo-standards.md")
        slug = _slug_from_path(brief_path)

        prompt = self._build_prompt(brief_content, standards, slug)
        prompt_path = PROMPTS_DIR / f"writer_input_{slug}.md"
        save_markdown(prompt, prompt_path)

        out_path = ARTICLES_DIR / f"{slug}.md"
        print(f"\n[{self.name}] Prompt sẵn sàng!")
        print(f"  Prompt : output/prompts/writer_input_{slug}.md")
        print(f"\n  --> Nói với Claude Code:")
        print(f'      "Đọc và xử lý output/prompts/writer_input_{slug}.md, lưu bài vào {out_path.relative_to(out_path.parent.parent.parent)}"')

        return {"brief": str(brief_path), "prompt_file": str(prompt_path), "output": str(out_path)}

    def run_all(self, briefs_dir: Path | None = None) -> dict:
        briefs_dir = briefs_dir or BRIEFS_DIR
        brief_files = list_files(briefs_dir, "*.md")

        if not brief_files:
            print(f"  [WARNING] Không có brief files trong: {briefs_dir}")
            return {"prompts_created": 0, "files": []}

        print(f"\n{'='*60}")
        print(f"[{self.name}] Tạo prompts cho {len(brief_files)} briefs...")

        standards = load_file(STANDARDS_DIR / "content-seo-standards.md")
        results: list = []

        for brief_path in brief_files:
            brief_content = load_file(brief_path)
            slug = _slug_from_path(brief_path)
            prompt = self._build_prompt(brief_content, standards, slug)
            prompt_path = PROMPTS_DIR / f"writer_input_{slug}.md"
            save_markdown(prompt, prompt_path)
            results.append({"brief": brief_path.name, "prompt": f"output/prompts/writer_input_{slug}.md"})
            print(f"  ✓ {prompt_path.name}")

        print(f"\n[{self.name}] {len(results)} prompts sẵn sàng!")
        print(f"\n  --> Nói với Claude Code:")
        print(f'      "Xử lý tất cả files trong output/prompts/ có tên bắt đầu bằng writer_input_"')

        return {"prompts_created": len(results), "files": results}

    def run_improve(self, article_path: str | Path, feedback: str = "") -> dict:
        article_path = Path(article_path)
        print(f"\n{'='*60}")
        print(f"[{self.name}] Chuẩn bị prompt cải thiện: {article_path.name}")

        existing = load_file(article_path)
        if not existing:
            return {"error": str(article_path)}

        standards = load_file(STANDARDS_DIR / "content-seo-standards.md")
        slug = _slug_from_path(article_path)

        prompt = f"""{WRITER_SYSTEM_PROMPT}

---

## INPUT DATA — Ngày {datetime.now().strftime('%Y-%m-%d')}

**Nhiệm vụ**: Cải thiện bài viết đã có

### Bài viết hiện tại:
{existing[:5000]}

### Feedback / Yêu cầu:
{feedback if feedback else "Audit và cải thiện toàn diện: on-page SEO, E-E-A-T, readability."}

### Tiêu chuẩn:
{standards[:1000]}

---

## NHIỆM VỤ

Cải thiện bài viết trên, giữ nguyên cấu trúc nhưng nâng cao chất lượng.
Liệt kê những gì đã thay đổi ở cuối bài.
Lưu kết quả vào: `{article_path.relative_to(article_path.parent.parent.parent)}`
"""
        prompt_path = PROMPTS_DIR / f"writer_improve_{slug}.md"
        save_markdown(prompt, prompt_path)

        print(f"\n[{self.name}] Prompt sẵn sàng!")
        print(f"  Prompt : output/prompts/writer_improve_{slug}.md")
        print(f"\n  --> Nói với Claude Code:")
        print(f'      "Đọc và xử lý output/prompts/writer_improve_{slug}.md"')

        return {"article": str(article_path), "prompt_file": str(prompt_path)}

    def _build_prompt(self, brief_content: str, standards: str, slug: str) -> str:
        return f"""{WRITER_SYSTEM_PROMPT}

---

## INPUT DATA — Ngày {datetime.now().strftime('%Y-%m-%d')}

### Content Brief:
{brief_content}

### Tiêu chuẩn viết bài (tóm tắt):
{standards[:1500]}

---

## NHIỆM VỤ

Viết bài hoàn chỉnh theo brief trên bằng tiếng Việt.
Đảm bảo chuẩn SEO và engaging cho người đọc.
Kết thúc bằng SEO Score self-evaluation (X/10).
Lưu kết quả vào: `output/articles/{slug}.md`
"""
