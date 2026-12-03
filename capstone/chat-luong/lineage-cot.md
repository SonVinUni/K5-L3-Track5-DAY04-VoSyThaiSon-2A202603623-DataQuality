# Lineage cấp cột · bài làm cá nhân SonVinUni

Mỗi cạnh dưới đây mô tả một phụ thuộc của cột đích vào cột nguồn trong pipeline CaseCo. INDIRECT bao gồm cả điều kiện giữ dòng, ghép bảng và chọn nhánh trong biểu thức.

| Cột đích | Cột nguồn | Loại | Kiểu con | Bước SQL |
|---|---|---|---|---|
| stg_chuyen_di.chuyen_id | chuyen_di.chuyen_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.kenh | chuyen_di.kenh | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.ket_thuc_luc | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_thanh_toan.chuyen_id | thanh_toan.chuyen_id | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.so_tien | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.don_vi | thanh_toan.don_vi | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.ket_thuc_luc | DIRECT | TRANSFORMATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.kenh | DIRECT | IDENTITY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.so_tien | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| dac_trung_tai_xe.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.ket_thuc_luc | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |

## Phân tích tác động

**Thay đổi:** Ứng dụng gửi thêm một giá trị trạng thái chưa có trong danh mục đã thống nhất.
**Cột hạ nguồn bị ảnh hưởng:** `chuyen_di.trang_thai` đi qua bộ lọc của `stg_chuyen_di`; từ đó `doanh_thu_theo_kenh.so_chuyen` và `doanh_thu_theo_kenh.doanh_thu_vnd` có thể thấp hơn thực tế. Bước 4 đọc bảng gốc, nên `dac_trung_tai_xe.ty_le_huy` và `dac_trung_tai_xe.gia_tb_vnd` cũng có thể bị tính khác cách hiểu nghiệp vụ.
**Báo cho:** Trưởng bộ phận Vận hành, Giám đốc Kinh doanh và Trưởng phòng Tài chính.
**Chặn, cảnh báo hay cách ly:** Cách ly các dòng có trạng thái ngoài danh mục trước khi tổng hợp.
**Vì sao:** Đổi trạng thái làm thay đổi dòng được giữ ở bước 1 mà không cần đổi kiểu hay tên cột. Bước 4 không dùng bảng đã lọc ở bước 1, nên hai đầu ra có thể lệch theo hai cách khác nhau.

## Chất lượng cho mô hình

**Đặc trưng nào bị lỗi tuần 48 làm sai, và sai theo hướng nào:** `ty_le_huy` có thể bị kéo thấp vì một trạng thái lạ vẫn vào mẫu số nhưng không vào nhánh `huy`. `gia_tb_vnd` có thể thay đổi vì nhánh `hoan_thanh` bỏ qua cước của trạng thái lạ; hướng tăng hay giảm phụ thuộc cước của các chuyến bị bỏ.
**Lệch giữa lúc huấn luyện và lúc chạy:** Nếu tập huấn luyện chuẩn hóa trạng thái trước khi tính đặc trưng, còn bước 4 khi chạy thật đọc thẳng `chuyen_di` và so chuỗi gốc, cùng một chuyến sẽ được tính khác nhau. Cần dùng chung quy tắc và phiên bản biến đổi ở cả hai thời điểm.
**Quy tắc nào của nhóm nên chạy trước bước 4:** DQ-R03 kiểm miền trạng thái; DQ-R05 và DQ-R06 kiểm mã tài xế; DQ-R02 và DQ-R15 cảnh báo cước bất thường.
