# Claude Code Workspace — D:\Claude Code

## Dự án chính: SEO Master Agent

Workspace tự động hóa SEO tại `seo-workspace/`. Gồm 2 lớp:
- **Python layer** (`main.py`): thu thập dữ liệu SerpAPI, build prompts sẵn sàng
- **Claude Code layer** (tôi): phân tích dữ liệu, viết nội dung, tạo báo cáo

Chỉ cần `SERPAPI_KEY` trong `.env`. Không cần ANTHROPIC_API_KEY.

## Slash Commands có sẵn

| Command | Chức năng |
|---------|-----------|
| `/seo-research` | Sub-Agent 1: Keyword research + SERP + competitor analysis |
| `/seo-architect` | Sub-Agent 2: Topical map + topic clusters + content briefs |
| `/seo-write` | Sub-Agent 5: Viết bài SEO hoàn chỉnh từ content brief |
| `/seo-optimize` | Sub-Agent 3: On-page + technical SEO audit |
| `/seo-monitor` | Sub-Agent 4: Rank tracking + algorithm monitor + báo cáo |
| `/seo-master` | MasterAgent: chạy tất cả 5 sub-agents theo thứ tự |
| `/keyword-research` | Skill thủ công: phân tích từ khóa với Claude |
| `/content-brief` | Skill thủ công: tạo content brief chuẩn SEO |
| `/content-writer` | Skill thủ công: viết bài từ brief |
| `/topical-map` | Skill thủ công: xây dựng topical map |
| `/seo-audit` | Skill thủ công: audit on-page + technical |

## Cấu trúc seo-workspace/

```
seo-workspace/
├── main.py                    # CLI entry point
├── config.py                  # Paths, env vars
├── agents/                    # 5 sub-agents + master
│   ├── researcher_agent.py    # Sub-Agent 1: SerpAPI fetch + prompt builder
│   ├── architect_agent.py     # Sub-Agent 2: Topical map + briefs
│   ├── writer_agent.py        # Sub-Agent 5: Content writer
│   ├── optimizer_agent.py     # Sub-Agent 3: SEO audit
│   ├── monitor_agent.py       # Sub-Agent 4: Rank tracker
│   └── master_agent.py        # Orchestrator
├── tools/
│   ├── serpapi_tools.py       # Wrappers cho serpapi_helpers.py
│   └── file_tools.py          # File I/O utilities
├── prompts/                   # System prompts cho từng agent
├── skills/                    # 12 Claude skill templates (MD)
├── standards/                 # 5 SEO standards documents
├── output/
│   ├── prompts/               # Prompt files sẵn sàng cho Claude xử lý
│   ├── briefs/                # Content briefs từ Sub-Agent 2
│   ├── articles/              # Bài viết từ Sub-Agent 5
│   └── reports/               # Báo cáo từ Sub-Agent 4
└── scripts/
    └── serpapi_helpers.py     # SerpAPI integration (482 lines)
```

## Workflow chuẩn cho dự án SEO mới

```
1. python main.py research --niche "..." --keywords "..." --domain "..."
   → /seo-research (để Claude xử lý dữ liệu)

2. python main.py architect --topic "..."
   → /seo-architect (để Claude tạo topical map + briefs)

3. python main.py write --all
   → /seo-write (để Claude viết từng bài)

4. python main.py optimize --domain "..."
   → /seo-optimize (để Claude audit)

5. python main.py monitor --domain "..." --keywords "..."
   → /seo-monitor (để Claude tạo báo cáo)
```
