# Quy tắc chất lượng cho CDE · bài làm cá nhân SonVinUni

Các owner và ngưỡng dưới đây là quy ước đề xuất cho tình huống CaseCo. Khi áp dụng thực tế cần đối chiếu với bên nghiệp vụ. Quy tắc đo loại lỗi nên tiếp tục bắt được dữ liệu khác tuần.

### DQ-R01 · Chuyến hoàn thành có cước

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến có trạng thái hoan_thanh |
| Ngưỡng | 0 dòng thiếu cước mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R01; chạy lúc 06:00 |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Kinh doanh |
| Phục vụ quyết định | Tổng doanh thu theo kênh |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R02 · Cước không âm

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến có trạng thái hoan_thanh |
| Ngưỡng | 0 dòng cước âm mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R02; chạy lúc 06:00 |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Chuyên viên đối soát cước |
| Phục vụ quyết định | Tổng doanh thu và cước bình quân |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R03 · Trạng thái theo danh mục

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.trang_thai` · mọi chuyến |
| Ngưỡng | 0 dòng ngoài danh mục mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R03; chạy lúc 06:00 |
| Owner | Trưởng bộ phận Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Kinh doanh |
| Phục vụ quyết định | Số chuyến hoàn thành trên dashboard |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R04 · Chuyến hoàn thành có giờ kết thúc

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.trang_thai` · chuyến hoan_thanh |
| Ngưỡng | 0 dòng thiếu giờ kết thúc mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R04; chạy lúc 06:00 |
| Owner | Trưởng bộ phận Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Điều phối viên chuyến đi |
| Phục vụ quyết định | Số chuyến theo ngày kết thúc |

**Nguồn:** Codex · **Hành động khi trượt:** cảnh báo



### DQ-R05 · Chuyến hoàn thành có tài xế

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · chuyến hoan_thanh |
| Ngưỡng | 0 dòng thiếu mã tài xế mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R05; chạy lúc 06:00 |
| Owner | Trưởng bộ phận Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Chuyên viên quản lý tài xế |
| Phục vụ quyết định | Thưởng và phân chuyến cho tài xế |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R06 · Mã tài xế đúng mẫu

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · mọi mã tài xế không rỗng |
| Ngưỡng | 0 dòng sai mẫu mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R06; chạy lúc 06:00 |
| Owner | Trưởng bộ phận Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Chuyên viên quản lý tài xế |
| Phục vụ quyết định | Ghép dữ liệu và tính đặc trưng tài xế |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R07 · Kênh theo danh mục

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.kenh` · mọi kênh không rỗng |
| Ngưỡng | 0 dòng ngoài danh mục mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R07; chạy lúc 06:00 |
| Owner | Giám đốc Kinh doanh |
| Khi trượt | Mở sự cố mức 2, báo Chuyên viên phân tích kênh |
| Phục vụ quyết định | Doanh thu và số chuyến theo kênh |

**Nguồn:** Codex · **Hành động khi trượt:** cảnh báo

### DQ-R08 · Chuyến hoàn thành có kênh

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.kenh` · chuyến hoan_thanh |
| Ngưỡng | 0 dòng thiếu kênh mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R08; chạy lúc 06:00 |
| Owner | Giám đốc Kinh doanh |
| Khi trượt | Mở sự cố mức 3, báo Chuyên viên phân tích kênh |
| Phục vụ quyết định | Phân bổ số chuyến theo kênh |

**Nguồn:** Codex · **Hành động khi trượt:** cảnh báo

### DQ-R09 · Khoản thu thành công có số tiền

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `thanh_toan.so_tien` · thanh toán thanh_cong |
| Ngưỡng | 0 dòng thiếu số tiền mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R09; chạy lúc 06:00 |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Chuyên viên đối soát thanh toán |
| Phục vụ quyết định | Tổng tiền thu thành công |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R10 · Số tiền thu không âm

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.so_tien` · thanh toán thanh_cong |
| Ngưỡng | 0 dòng số tiền âm mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R10; chạy lúc 06:00 |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Chuyên viên đối soát thanh toán |
| Phục vụ quyết định | Tổng tiền thu thành công |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R11 · Đơn vị tiền theo danh mục

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.don_vi` · mọi đơn vị tiền không rỗng |
| Ngưỡng | 0 dòng ngoài danh mục mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R11; chạy lúc 06:00 |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Chuyên viên đối soát thanh toán |
| Phục vụ quyết định | Quy đổi tiền thu trước khi tổng hợp |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R12 · Khoản thu có đơn vị

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `thanh_toan.don_vi` · thanh toán thanh_cong |
| Ngưỡng | 0 dòng thiếu đơn vị mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R12; chạy lúc 06:00 |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Chuyên viên đối soát thanh toán |
| Phục vụ quyết định | Quy đổi và cộng doanh thu |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R13 · Ghi nhận trước kỳ báo cáo kế tiếp

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.trang_thai` · chuyến hoan_thanh đã đến hạn chạy 06:00 |
| Ngưỡng | 0 dòng đến sau kỳ chạy kế tiếp mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R13; chạy lúc 06:00 |
| Owner | Trưởng bộ phận Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Kinh doanh |
| Phục vụ quyết định | Số chuyến và doanh thu theo ngày |

**Nguồn:** Codex · **Hành động khi trượt:** cảnh báo

### DQ-R14 · Mã chuyến không lặp

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.chuyen_id` · mọi mã chuyến không rỗng |
| Ngưỡng | 0 dòng thừa theo mã mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R14; chạy lúc 06:00 |
| Owner | Trưởng bộ phận Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Trưởng phòng Tài chính |
| Phục vụ quyết định | Đếm chuyến và ghép thanh toán không nhân đôi |

**Nguồn:** Codex · **Hành động khi trượt:** cách ly

### DQ-R15 · Cước đối chiếu khoản thu sau quy đổi

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến hoàn thành không có mã khuyến mãi, có một bản ghi chuyến và thanh toán thành công |
| Ngưỡng | 0 cặp lệch quá 50% và ít nhất 20000 VND mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R15; chạy lúc 06:00 |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Chuyên viên đối soát thanh toán |
| Phục vụ quyết định | Phát hiện sai đơn vị hoặc cước cần đối soát |

**Nguồn:** Codex · **Hành động khi trượt:** cảnh báo

### DQ-R16 · Kết thúc không trước lúc đặt

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.trang_thai` · chuyến hoan_thanh có hai mốc thời gian đọc được |
| Ngưỡng | 0 dòng đảo thứ tự thời gian mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R16; chạy lúc 06:00 |
| Owner | Trưởng bộ phận Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Điều phối viên chuyến đi |
| Phục vụ quyết định | Thời lượng chuyến và đặc trưng tài xế |

**Nguồn:** Codex · **Hành động khi trượt:** cảnh báo

### DQ-R17 · Kết thúc không sau lúc ghi nhận

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.trang_thai` · chuyến hoan_thanh có giờ kết thúc và ghi nhận |
| Ngưỡng | 0 dòng kết thúc sau ghi nhận mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R17; chạy lúc 06:00 |
| Owner | Trưởng bộ phận Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Điều phối viên chuyến đi |
| Phục vụ quyết định | Báo cáo theo ngày kết thúc |

**Nguồn:** Codex · **Hành động khi trượt:** cảnh báo

### DQ-R18 · Thanh toán không trước lúc đặt

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.so_tien` · thanh toán thành công có chuyến đối ứng |
| Ngưỡng | 0 khoản thu trước lúc đặt mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R18; chạy lúc 06:00 |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Điều phối viên chuyến đi |
| Phục vụ quyết định | Đối soát thời điểm giao dịch với chuyến |

**Nguồn:** Codex · **Hành động khi trượt:** cảnh báo

## Ghi chú về quy tắc chưa có vi phạm

DQ-R04, R08, R09, R10, R11 và R12 trả về 0 trên tuần 48 vì tuần này không có dòng vi phạm đúng điều kiện của từng quy tắc. Vẫn giữ để kiểm loại lỗi ở các tuần sau. Số 0 tự nó không chứng minh truy vấn đúng; cần chạy thêm trên mẫu có chủ ý chứa lỗi tương ứng trước khi áp dụng vận hành.
