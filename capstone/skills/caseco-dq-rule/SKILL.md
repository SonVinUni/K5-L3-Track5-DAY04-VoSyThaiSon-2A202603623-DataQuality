---
name: caseco-dq-rule
description: Viết và chấm quy tắc chất lượng dữ liệu CaseCo có ngưỡng đo được, owner nghiệp vụ và hành động khi trượt. Dùng khi tạo hoặc rà soát rule cho CDE.
---

# Viết và chấm quy tắc chất lượng CaseCo

Một quy tắc phải liên kết một chiều chất lượng, CDE và phạm vi, ngưỡng bằng số, cách đo, owner nghiệp vụ và hành động khi trượt.

## Khi người dùng muốn viết quy tắc

1. Làm rõ quyết định được phục vụ, CDE, bảng, phạm vi và chiều chất lượng nếu người dùng chưa nêu.
2. Điền thẻ theo `assets/the-quy-tac.md`, đủ bảy trường và ghi **Nguồn** đúng với người hoặc công cụ đã soạn thẻ; không ghi `Nhóm` khi chưa có người trong nhóm duyệt.
3. Tra CDE trong `references/owners.md`. Nếu CDE chưa có trong bảng, ghi `Cần nhóm điền` và dừng việc gán owner; không tự suy đoán.
4. Owner phải là đúng chức danh trong `owners.md`. Data Engineering, IT và team Data chỉ là custodian/kỹ thuật, không phải owner nghiệp vụ.
5. Ngưỡng phải là con số, có đơn vị và phạm vi. Không tự quyết ngưỡng; ghi `Đề xuất` và yêu cầu nhóm/nghiệp vụ xác nhận nếu nhóm chưa cung cấp.
6. Viết một truy vấn SQLite chỉ đọc, một câu `SELECT` trả về đúng một số đếm dòng vi phạm để dùng trong `dq_rules.sql`. Nếu cần thời điểm trích, dùng `:ngay_trich`; không lọc theo mã bản ghi hoặc ngày cụ thể của bộ dữ liệu mẫu. Có thể liệt kê dòng nghi vấn riêng sau truy vấn đếm, nhưng không dùng danh sách đó thay cho truy vấn quy tắc.

## Khi người dùng đưa một quy tắc để chấm

Trả lời `Đạt` hoặc `Chưa đạt`, liệt kê từng mục trượt, rồi đưa bản viết lại chỉ khi các thông tin còn thiếu đã được xác nhận. Không tự điền owner hoặc ngưỡng còn thiếu.

## Bảng kiểm, đủ cả 6 mới đạt

1. Có đúng một chiều trong sáu chiều: Chính xác, Đầy đủ, Nhất quán, Kịp thời, Duy nhất hoặc Hợp lệ.
2. Nêu rõ CDE, bảng/cột và phạm vi áp dụng.
3. Ngưỡng là con số kèm đơn vị và điều kiện so sánh.
4. Cách đo có thể chạy được và bắt loại lỗi, không bắt một mã cụ thể.
5. Owner là chức danh nghiệp vụ có trong `references/owners.md`; steward/custodian được tách riêng.
6. Có quyết định phục vụ, hành động khi trượt và mức sự cố 1, 2 hoặc 3.

## Ràng buộc

- Không gán owner là Data Engineering, IT, team Data hoặc một phòng ban chung; nếu CDE chưa có owner thì giữ `Cần nhóm điền` và hỏi nhóm xác nhận.
- Không tự chọn ngưỡng, mức độ hoặc SLA thay nhóm/nghiệp vụ; đánh dấu đề xuất và nêu thông tin cần xác nhận.
- Không sửa dữ liệu nguồn để làm quy tắc xanh và không tạo quy tắc chỉ nhắm vào một ID.
