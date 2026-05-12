# Sub-Agent 1: SEO Researcher

Chạy Sub-Agent 1 để thu thập dữ liệu SerpAPI (keywords, SERP top 10, competitor pages) rồi phân tích kết quả.

## Hướng dẫn sử dụng

**Cú pháp:** `/seo-research --niche "..." --keywords "kw1,kw2" --domain "domain.com"`

**Đầu vào (từ $ARGUMENTS):**
- `--niche`: Ngành/chủ đề chính (bắt buộc)
- `--keywords`: Các seed keywords, cách nhau bởi dấu phẩy (bắt buộc)
- `--domain`: Domain đối thủ hoặc domain cần nghiên cứu (tuỳ chọn)

## Quy trình thực hiện

### Bước 1: Chạy Python agent để thu thập dữ liệu

Yêu cầu user chạy lệnh sau trong terminal:

```bash
cd "D:\Claude Code\.claude\seo-workspace"
python main.py research $ARGUMENTS
```

Sau khi chạy xong, Python sẽ tạo ra:
- `output/research_data.json` — dữ liệu SerpAPI thô
- `output/prompts/researcher_input.md` — prompt đã build sẵn cho Claude

### Bước 2: Đọc và xử lý prompt

Đọc file `D:\Claude Code\.claude\seo-workspace\output\prompts\researcher_input.md`.

Áp dụng skill `keyword-research` (từ `skills/keyword-research.md`) để:
1. Phân tích search intent của từng keyword
2. Đánh giá Keyword Difficulty (KD 1-100)
3. Phân nhóm theo topic cluster
4. Gán mức ưu tiên P1/P2/P3

Áp dụng skill `serp-analysis` (từ `skills/serp-analysis.md`) để:
1. Phân tích top 10 SERP cho target keyword
2. Xác định SERP features (featured snippet, PAA, local pack...)
3. Đánh giá content format đang thắng

Áp dụng skill `competitor-analysis` (từ `skills/competitor-analysis.md`) để:
1. Phân tích content gap
2. Đánh giá điểm mạnh/yếu của đối thủ
3. Xác định cơ hội nội dung

### Bước 3: Lưu kết quả

Lưu kết quả phân tích vào `D:\Claude Code\.claude\seo-workspace\output\keyword_strategy.md` với format:

```markdown
# Keyword Strategy: [Niche]

## Executive Summary
...

## Keyword Clusters
| Từ khóa | Intent | KD | Cluster | Ưu tiên |
|---------|--------|----|---------|---------|
| ...     | I/C/T  | XX | ...     | P1/P2/P3|

## SERP Analysis
...

## Competitor Analysis
...

## Recommended Next Steps
→ Chạy `/seo-architect --topic "[pillar topic chính]"` để tạo topical map
```
