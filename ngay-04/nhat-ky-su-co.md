# Nhật ký sự cố chất lượng dữ liệu · bài làm cá nhân SonVinUni

### DQ-1 · Doanh thu cộng số tiền khác đơn vị

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | Kiểm soát đơn vị trước khi cộng `so_tien` thành `doanh_thu_vnd`; cần đưa vào kiểm tra tích hợp của bước 3 |
| Phát hiện lúc, bởi | 03/12/2026, SonVinUni đối chiếu CSV thanh toán với SQL tổng hợp |
| Mức độ | 1 · có thể làm sai quyết định dựa trên doanh thu theo kênh |
| Owner | Trưởng phòng Tài chính |
| SLA | 4 giờ để khoanh vùng theo phương án mức 1 của bài CaseCo |
| Ảnh hưởng | `doanh_thu_theo_kenh.doanh_thu_vnd` có thể thấp hơn tổng tiền sau quy đổi; dashboard theo kênh dùng cột này |
| Trạng thái | Đang điều tra; chưa sửa nguồn và chưa đóng sự cố |

**Dữ kiện:** (D1) CSV thanh toán có cột `don_vi` và có hơn một đơn vị tiền. (D2) `02_stg_thanh_toan.sql` giữ cả `so_tien` và `don_vi`. (D3) `03_doanh_thu_theo_kenh.sql` dùng `SUM(t.so_tien)` để tạo cột `doanh_thu_vnd`, không đọc `t.don_vi`. (D4) `scripts/chay_pipeline.py` chạy bốn bước SQL và in dashboard, không chạy kiểm tra đơn vị trước bước 3. (D5) Bộ quy tắc trong `dq_rules.sql` hiện được chạy riêng qua `labkit`, chưa nối vào luồng `chay_pipeline.py`.

**5 lần vì sao**

1. Vì sao doanh thu theo kênh có thể thấp hơn số tiền đã thu? Vì bước 3 cộng trực tiếp giá trị số ở các dòng có đơn vị khác nhau (D1, D3).
2. Vì sao phép cộng không đưa các dòng về cùng đơn vị? Vì bước 3 không dùng cột `don_vi` dù bước 2 đã giữ cột đó (D2, D3).
3. Vì sao giá trị sai có thể tới dashboard? Vì luồng chạy tạo và in bảng tổng hợp ngay sau SQL mà không có điều kiện dừng ở ranh giới đơn vị (D3, D4).
4. Vì sao kiểm tra SQL hiện có chưa ngăn được lần chạy này? Vì `dq_rules.sql` được chạy riêng để tự kiểm, không phải bước bắt buộc trước phép tổng hợp (D4, D5).
5. Vì sao cần xử lý ở cấp quy trình? Vì chỉ sửa từng dòng không làm bước 3 hiểu đơn vị ở những kỳ dữ liệu sau; cần quy ước quy đổi, kiểm thử tích hợp và trách nhiệm duyệt thay đổi ở nguồn (D1–D5).

**Nguyên nhân gốc:** Luồng tổng hợp thiếu phép quy đổi và chốt đơn vị trước khi ghi cột `doanh_thu_vnd`; quy tắc kiểm soát chưa được nối thành cổng kiểm tra bắt buộc. Đây là nguyên nhân ở pipeline được chứng minh bởi SQL; lý do tổ chức chưa bổ sung cổng kiểm tra vẫn cần xác minh. · **Nhánh xương cá:** hệ thống

**Sửa ở nguồn:** Bên cung cấp giữ `don_vi` rõ ràng; owner Tài chính xác nhận quy tắc quy đổi. Sau đó custodian sửa bước tổng hợp trên nhánh riêng, đối chiếu số tiền trước và sau và chỉ triển khai khi được duyệt. · **Quy tắc mới:** Trước bước 3, so tổng `so_tien` sau quy đổi với tổng dùng cho dashboard theo ngày và kênh; ngưỡng đề xuất 0 VND chênh lệch do đơn vị, owner xác nhận trước khi áp dụng. · **Cần hỏi thêm:** Chính sách làm tròn, trường hợp hoàn tiền/phụ phí, kỳ dữ liệu cần tính lại và người ký duyệt việc chạy lại dashboard.
