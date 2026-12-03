# Nháp phiếu ra lớp cá nhân

1. Chiều **Đầy đủ** hỏng: một phần ca dương tính không đi vào số liệu hằng ngày. Pipeline vẫn chạy xanh vì các bước xử lý không báo lỗi; trạng thái chạy thành công không chứng minh đã nhận đủ dòng. Cần đối chiếu số bản ghi đầu vào và số bản ghi được báo cáo, đặt ngưỡng thiếu **0 ca** trước khi công bố.

2. **Train-serve skew** là khi dữ liệu hoặc phép biến đổi đặc trưng của mô hình lúc chạy khác lúc huấn luyện. Với mô hình chấm điểm tài xế, chọn CDE `so_chuyen_hoan_thanh_7_ngay`: cùng một tập chuyến đối chứng, tính đặc trưng bằng luồng huấn luyện và luồng phục vụ, rồi đếm tài xế có hai giá trị khác nhau. Đây là chiều **Nhất quán**; ngưỡng đề xuất **0 tài xế lệch** trước khi phát điểm, nếu trượt thì dừng phát điểm và kiểm tra lineage của bộ lọc trạng thái.
