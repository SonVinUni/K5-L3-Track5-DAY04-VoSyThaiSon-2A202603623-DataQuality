# Hợp đồng chất lượng dữ liệu · bài làm cá nhân SonVinUni

Hợp đồng này là phương án cho dữ liệu CaseCo. Bên cung cấp và bên sử dụng cần xác nhận trước khi dùng làm cam kết vận hành.

**Bên cung cấp:** Hệ thống đặt chuyến và hệ thống thanh toán CaseCo.
**Bên sử dụng:** Bộ phận kinh doanh, tài chính, vận hành và nhóm xây mô hình tài xế.
**Owner hợp đồng (chức danh):** Giám đốc Kinh doanh.

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS |
|---|---|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | INTEGER | VND cho một chuyến | Không âm; chuyến hoàn thành phải có giá trị | DQ-R01, DQ-R02, DQ-R15 | accuracy, completeness, conformity |
| chuyen_di.trang_thai | TEXT | Mã trạng thái | hoan_thanh hoặc huy; chuyến hoàn thành có giờ kết thúc | DQ-R03, DQ-R04, DQ-R13, DQ-R16, DQ-R17 | conformity, consistency, timeliness |
| chuyen_di.tai_xe_id | TEXT | TX và bốn chữ số | Mã có đúng sáu ký tự; chuyến hoàn thành không được rỗng | DQ-R05, DQ-R06 | completeness, conformity |
| chuyen_di.kenh | TEXT | Mã kênh | ung_dung, doi_tac hoặc doanh_nghiep | DQ-R07, DQ-R08 | completeness, conformity |
| thanh_toan.so_tien | INTEGER | Giá trị theo thanh_toan.don_vi | Không âm; thanh toán thành công phải có số tiền | DQ-R09, DQ-R10, DQ-R18 | completeness, conformity, consistency |
| thanh_toan.don_vi | TEXT | Mã đơn vị tiền | VND hoặc nghin_VND; thanh toán thành công không được rỗng | DQ-R11, DQ-R12 | completeness, conformity |

## Thay đổi và vi phạm

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 7
**Khi bên cung cấp vi phạm hợp đồng, ai quyết định chặn pipeline:** Owner nghiệp vụ của CDE liên quan; Giám đốc Kinh doanh quyết định khi ảnh hưởng báo cáo liên phòng ban.
**dbt contract có bắt được đổi đơn vị không:** Không nếu số tiền vẫn là INTEGER và tên cột không đổi. Phải kiểm `don_vi`, quy đổi trước khi cộng và đối chiếu tiền đã quy đổi với cước theo DQ-R15.

Quy trình đề xuất: bên cung cấp báo trước thay đổi, owner duyệt miền giá trị và phiên bản quy tắc, custodian chạy thử trên dữ liệu mẫu rồi mới triển khai. Khi vi phạm, cách ly hoặc cảnh báo theo `sla.csv`; không tự sửa số tiền trong dữ liệu nguồn.
