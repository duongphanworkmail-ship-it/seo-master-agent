# Sub-Agent 4: SEO Monitor

Chạy Sub-Agent 4 để theo dõi thứ hạng từ khóa, phát hiện ảnh hưởng từ Google algorithm updates, và tạo báo cáo định kỳ.

## Hướng dẫn sử dụng

**Cú pháp:** `/seo-monitor --domain "domain.com" --keywords "kw1,kw2,kw3"`

**Đầu vào (từ $ARGUMENTS):**
- `--domain`: Domain cần theo dõi (bắt buộc)
- `--keywords`: Danh sách từ khóa cần track, cách nhau bởi dấu phẩy (bắt buộc)
- `--market`: Thị trường (mặc định: vn)
- `--report`: Loại báo cáo — weekly / monthly / custom (mặc định: weekly)

## Quy trình thực hiện

### Bước 1: Chạy Python agent

Yêu cầu user chạy lệnh sau:

```bash
cd "D:\Claude Code\.claude\seo-workspace"
python main.py monitor $ARGUMENTS
```

Python sẽ:
- Fetch thứ hạng hiện tại qua SerpAPI cho từng keyword
- Fetch dữ liệu algorithm updates gần đây
- So sánh với `output/rank_data.json` (nếu có — lần chạy trước)
- Tạo `output/prompts/monitor_input.md`

### Bước 2: Đọc và xử lý prompt

Đọc file `D:\Claude Code\.claude\seo-workspace\output\prompts\monitor_input.md`.

Áp dụng skill `rank-tracker` (từ `skills/rank-tracker.md`) để:
1. Phân tích biến động thứ hạng (tăng/giảm/mới vào top)
2. Phân loại nguyên nhân: content, technical, link, algorithm
3. Xác định keywords cần ưu tiên cải thiện

Áp dụng skill `algorithm-update-monitor` (từ `skills/algorithm-update-monitor.md`) để:
1. Kiểm tra có algorithm update nào gần đây không
2. Đánh giá site có bị ảnh hưởng không
3. Đề xuất recovery actions nếu bị penalty

Áp dụng skill `seo-report-generator` (từ `skills/seo-report-generator.md`) để tổng hợp báo cáo.

### Bước 3: Lưu kết quả

Lưu báo cáo vào `D:\Claude Code\.claude\seo-workspace\output\reports\report_[YYYY-MM-DD].md`:

```markdown
# SEO Report: [domain]
Period: [from] → [to]

## 📊 Ranking Summary
| Keyword | Tuần trước | Tuần này | Thay đổi |
|---------|-----------|---------|---------|
| ...     | #X        | #Y      | ▲/▼ Z   |

## 🔔 Algorithm Updates
...

## 🚀 Wins & Opportunities
...

## ⚠️ Issues & Actions
...

## Next Steps
...
```

Cập nhật `output/rank_data.json` với dữ liệu thứ hạng mới nhất để so sánh lần chạy sau.
