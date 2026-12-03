# Bài viết cá nhân trước buổi Ngày 5

Tôi chọn báo cáo doanh thu theo kênh của CaseCo. Trưởng phòng Tài chính dùng báo cáo này để đối chiếu khoản thu và cân nhắc phân bổ nguồn lực giữa các kênh. Tôi chọn `chuyen_di.gia_cuoc_vnd` làm CDE vì đây là giá trị đầu vào của doanh thu; một khoản cước thiếu hoặc sai có thể làm tổng tiền lệch dù số chuyến vẫn đúng.

Tôi đề xuất ba quy tắc, đều đo trên chuyến có trạng thái `hoan_thanh` mỗi lần trích lúc 06:00. Thứ nhất, **Đầy đủ**: số chuyến thiếu `gia_cuoc_vnd` phải bằng **0**. Đếm các dòng hoàn thành có giá cước rỗng; nếu có, cách ly dòng khỏi tổng doanh thu, báo Trưởng phòng Tài chính để đối soát nguồn. Thứ hai, **Hợp lệ**: số chuyến có cước âm phải bằng **0**. Đếm `gia_cuoc_vnd < 0`; nếu trượt, cách ly khoản cước và báo Trưởng phòng Tài chính kiểm tra loại giao dịch trước khi cộng. Thứ ba, **Chính xác**: số chuyến có cước lệch khoản thanh toán sau quy đổi đơn vị quá **20.000 VND và 50% giá cước** phải bằng **0**. Ghép theo `chuyen_id`, quy đổi `nghin_VND` về VND rồi đếm chênh lệch vượt cả hai mốc; nếu trượt, cảnh báo Trưởng phòng Tài chính kiểm tra ưu đãi, phí và nguồn ghi tiền. Quy tắc thứ ba là tín hiệu đối soát, chưa tự khẳng định dòng nào sai.

Với một lỗi ghi sai đơn vị cước, tôi ước **100.000 VND** nếu chặn ở nguồn, **1.000.000 VND** nếu sửa sau khi vào kho và **10.000.000 VND** nếu để lọt vào quyết định. Giả định chi phí xử lý là 100.000 VND mỗi giờ, lần lượt cần 1, 10 và 100 giờ công tính cả việc rà và tính lại báo cáo. Đây là ước lượng để so sánh mức thiệt hại, không phải chi phí đã phát sinh.

Trong bài 10 dòng, giá cước 47 VND là nghi vấn, chưa đủ căn cứ gọi là lỗi. Điều này nhắc tôi rằng quy tắc phát hiện giá trị lạ cần đưa tới người đối soát, còn kết luận sửa tiền phải dựa vào đơn vị và chứng từ gốc.

Tôi có dùng Codex để soạn và rà lại bài.
