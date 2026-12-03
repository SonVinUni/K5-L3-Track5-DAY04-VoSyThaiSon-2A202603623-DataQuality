# Charter quản trị dữ liệu CaseCo · v0 · bài làm cá nhân SonVinUni

> Charter này lớn dần qua 13 ngày. Ngày 4 bắt buộc mục "Lineage và chất lượng dữ liệu" (mốc trước buổi Ngày 5). Mục "Glossary & catalog" chép từ repo Ngày 3. Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Chép bảng RACI nhóm làm ở Ngày 2 vào đây ở Ngày 12.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

- **Owner chương trình chất lượng dữ liệu:** Giám đốc Kinh doanh

Owner từng CDE và người quản lý dữ liệu theo [bảng phân vai](../skills/caseco-dq-rule/references/owners.md). Đây là phương án cho tình huống CaseCo, cần bên nghiệp vụ duyệt trước khi áp dụng thật.
- **CDE và số quy tắc:** `chuyen_di.gia_cuoc_vnd` có 3, `chuyen_di.trang_thai` có 5, `chuyen_di.tai_xe_id` có 2, `chuyen_di.kenh` có 2, `thanh_toan.so_tien` có 3, `thanh_toan.don_vi` có 2 và `chuyen_di.chuyen_id` có 1; tổng 18 thẻ trong [quy-tac-cde.md](../chat-luong/quy-tac-cde.md).
- **Mức sự cố và hạn khoanh vùng:** mức 1 trong 4 giờ, mức 2 trong 24 giờ, mức 3 trong 72 giờ. Mức và người nhận thông báo của từng quy tắc ở [sla.csv](../chat-luong/sla.csv).
- **Chặn hay cảnh báo:** quy tắc thiếu hoặc sai dữ liệu tiền, trạng thái và khóa trùng đưa dòng lỗi vào vùng cách ly trước khi tổng hợp; sai kênh, trễ ghi nhận và chênh lệch cần xác minh phát cảnh báo để không dừng toàn bộ báo cáo khi phần còn lại vẫn dùng được.
- **Lineage và tác động:** [lineage-cot.md](../chat-luong/lineage-cot.md) lần theo trạng thái nguồn tới số chuyến, doanh thu theo kênh và đặc trưng tài xế. Thêm mã trạng thái mới có thể làm mất chuyến ở bước lọc nhưng vẫn đi vào bước tính đặc trưng từ bảng gốc.
- **Hợp đồng nguồn:** [hop-dong-chat-luong.md](../chat-luong/hop-dong-chat-luong.md) đề xuất báo trước 7 ngày khi đổi kiểu, đơn vị hoặc miền giá trị. Owner nghiệp vụ duyệt thay đổi trước khi triển khai.
- **Chi phí 1-10-100:** với một lỗi đơn vị tiền, ước 100.000 VND để chặn ở nguồn, 1.000.000 VND để đối soát và sửa sau khi vào kho, 10.000.000 VND nếu để lọt tới quyết định kinh doanh. Đây là ví dụ minh họa theo giả định lần lượt 1, 10 và 100 giờ xử lý ở mức 100.000 VND/giờ, không phải chi phí đã phát sinh.
- **Duyệt quy tắc và sự cố:** steward kiểm số liệu gốc, chạy lại SQL trên dữ liệu đối chứng; owner chốt ngưỡng, cách xử lý và nguyên nhân trước khi thay đổi nguồn hoặc đóng sự cố. Lưu bằng chứng trong thẻ, nhật ký và commit.
- **Nhịp rà:** chạy quy tắc trước các bước tổng hợp lúc 06:00 hằng ngày; steward rà cảnh báo hằng ngày, owner xem lại ngưỡng mỗi tháng và ngay khi nguồn hoặc hợp đồng đổi.

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.
