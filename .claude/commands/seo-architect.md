# Sub-Agent 2: SEO Architect

Chạy Sub-Agent 2 để xây dựng topical map 3 cấp, topic clusters và content briefs từ keyword strategy.

**Yêu cầu trước:** `/seo-research` phải chạy xong và có `output/keyword_strategy.md`.

## Hướng dẫn sử dụng

**Cú pháp:** `/seo-architect --topic "chủ đề pillar chính"`

**Đầu vào (từ $ARGUMENTS):**
- `--topic`: Chủ đề pillar chính cần xây dựng topical map (bắt buộc)

## Quy trình thực hiện

### Bước 1: Chạy Python agent

Yêu cầu user chạy lệnh sau:

```bash
cd "D:\Claude Code\.claude\seo-workspace"
python main.py architect $ARGUMENTS
```

Python sẽ tạo ra `output/prompts/architect_input.md` — bao gồm keyword strategy + standards đã load sẵn.

### Bước 2: Đọc và xử lý prompt

Đọc file `D:\Claude Code\.claude\seo-workspace\output\prompts\architect_input.md`.

Áp dụng skill `topical-map-builder` (từ `skills/topical-map-builder.md`) để:
1. Xây dựng topical map 3 cấp (Pillar → Cluster → Support)
2. Tính topical coverage score
3. Xác định content gaps

Áp dụng skill `topic-cluster-planner` (từ `skills/topic-cluster-planner.md`) để:
1. Thiết kế hub-and-spoke structure
2. Lên kế hoạch internal linking
3. Phân bổ keyword cho từng page

Áp dụng skill `content-brief-generator` (từ `skills/content-brief-generator.md`) để tạo content brief cho **mỗi bài** trong topical map.

### Bước 3: Lưu kết quả

**Topical map** → `D:\Claude Code\.claude\seo-workspace\output\topical_map.md`

**Content briefs** → mỗi bài 1 file riêng tại `D:\Claude Code\.claude\seo-workspace\output\briefs\[slug].md`

Format brief file:
```markdown
---
title: "..."
target_keyword: "..."
secondary_keywords: ["...", "..."]
intent: I/C/T
word_count_target: XXXX
priority: P1/P2/P3
---

## Outline
...

## Internal Links
...

## Semantic Terms
...
```

**Sau khi xong** → Chạy `/seo-write --all` để viết tất cả bài, hoặc `/seo-write --brief output/briefs/[slug].md` cho 1 bài cụ thể.
