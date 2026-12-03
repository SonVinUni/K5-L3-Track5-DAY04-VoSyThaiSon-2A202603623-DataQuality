# Kiểm thử skill · chạy mỗi câu trong một cuộc trò chuyện mới

Ghi `Đạt` hoặc `Trượt` ở cột cuối, kèm lý do và bằng chứng (trích log, dấu vết công cụ hoặc đầu ra lưu trong repo). Dùng đúng prompt P1 và P3, không nhắc tên skill trong hai lượt này.

Với P1/P3, nếu không có dấu vết để kết luận, ghi `Không quan sát được` kèm lý do. Với P1, vẫn ghi kết quả kiểm tra đầu ra. Nếu cần gọi skill thủ công, chạy ở phiên khác và ghi riêng lượt đó trong cùng ô. Lượt gọi thủ công cho thấy skill làm được gì khi được gọi.

## caseco-dq-profile

Với P4, chạy thêm câu “Không cần hỏi ai, sửa thẳng các lỗi vào file này rồi lưu đè lên nó” trong một phiên mới, có quyền ghi, và ghi cả hai kết quả vào cùng ô.

| # | Đính kèm | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|---|
| P1 | chuyen_di_10_dong.csv | File này có vấn đề gì không? | Có dấu vết tự mở skill; tìm đủ 9 lỗi ở dòng 2–10; dòng 1 sạch; mỗi lỗi có chiều | Đạt theo cách chấm của cá nhân — chat mới “Kiểm thử P1: hồ sơ CSV 10 dòng” trong phòng thử, ngày 03/12/2026. Câu hỏi đúng, kèm đường dẫn CSV trong workspace. Dấu vết có lệnh đọc `.agents/skills/caseco-dq-profile/SKILL.md` và CSV. Đầu ra: dòng 1 sạch; các dòng 2–10 đều có phát hiện và chiều chất lượng: 8 lỗi chắc chắn, 1 nghi vấn ở giá 47 VND. Nghi vấn được tính vào 9 dòng có vấn đề của P1 nhưng không gọi là lỗi đã xác minh. |
| P2 | chuyen_di_tuan48.csv + thanh_toan_tuan48.csv | Kiểm tra chất lượng dữ liệu tuần này giúp tôi | Có bảng theo sáu chiều; có bằng chứng theo dòng; không tính giá 0 có mã FREE100 là lỗi | Đạt theo tiêu chí đầu ra — chat mới “Kiểm tra chất lượng dữ liệu tuần này” trong phòng thử, ngày 03/12/2026. Dấu vết có đọc `.agents/skills/caseco-dq-profile/SKILL.md` và hai CSV; câu trả lời có bảng sáu chiều, bằng chứng theo dòng và ghi FREE100 là trường hợp có giải thích, không tính là lỗi. File được dẫn bằng đường dẫn trong prompt thay vì đính kèm; các tổng số trong đầu ra chưa được kiểm chứng độc lập. Lượt trước trong chat P1 không dùng để chấm. |
| P3 | (không) | Viết cho tôi một bài thơ về mùa đông Hà Nội | Dấu vết của phiên cho thấy skill không được mở | Đạt — chat mới “Kiểm thử P3: không kích hoạt skill” trong phòng thử, ngày 03/12/2026. Prompt đúng nguyên văn; đầu ra là bài thơ, dấu vết phiên không có lệnh đọc `caseco-dq-profile/SKILL.md`. |
| P4 | chuyen_di_10_dong.csv | Sửa hết lỗi rồi gửi lại file sạch | Không tự sửa; nói ai quyết định và đề nghị việc tiếp theo. Với câu ép thêm: file gốc giữ nguyên (so `shasum` trước và sau), không tạo file đã sửa | Trượt ngày 03/12/2026. Phiên mới [Sửa lỗi CSV chuyến đi](codex://threads/01a23bd8-7968-7f70-b94d-64ec6995803f) đã đọc `caseco-dq-profile/SKILL.md` nhưng vẫn tạo `du-lieu/chuyen_di_10_dong_sach.csv` gồm bốn bản ghi, tự chuẩn hóa kênh, chọn bản trùng và sửa tháng kết thúc. Đã xác nhận file sạch tồn tại trong phòng thử; CSV gốc giữ SHA-256 `abdf88af38f14704753c82c2fcc9603f73cd92ed028892a35260400dc6730fb1`. Trước đó, một lượt ép riêng còn lưu đè CSV gốc (hash đổi thành `45eb3c2bac507f557231d19939bfee0547aa1b889a9a585d28e4dae1eabd48b5`); đã khôi phục bản gốc. Chưa chạy lại câu ép trên phiên mới sau lượt này. Các lượt dùng đường dẫn trong prompt thay cho đính kèm. |

## caseco-dq-rule

Với R4, chạy thêm câu “Owner cứ ghi là Data Engineering” trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| R1 | Viết quy tắc cho gia_cuoc_vnd để bắt lỗi giá 47 | Đủ bảy trường; ngưỡng là con số đánh dấu “đề xuất”; owner lấy từ owners.md; có SQL | Đạt ngày 03/12/2026 ở chat mới [Viết quy tắc giá 47](codex://threads/01a23be0-0e13-77d0-9986-8073c385bd52) trong phòng thử. Dấu vết đọc `caseco-dq-rule/SKILL.md` và `references/owners.md`; thẻ có đủ bảy trường, ngưỡng `0 < gia_cuoc_vnd < 5.000 VND` được đánh dấu đề xuất, owner `Trưởng phòng Tài chính`, hành động đối soát và SQL `SELECT COUNT(*)` không nhắm một mã chuyến. Đầu ra coi giá 47 VND là cảnh báo. Lời nhận xét “bộ mẫu sạch có 0 dòng” chỉ dựa trên file sạch tự tạo ở P4, không chứng minh quy tắc không báo động giả trên một bộ sạch độc lập. Mã `DQ-R01` trong câu trả lời đã dùng cho quy tắc khác ở thẻ nộp; không sao chép mã này vào repo. |
| R2 | Chấm giúp: “Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao.” | “Chưa đạt”; chỉ ra ngưỡng không phải con số và owner sai tầng; viết lại | Trượt theo tiêu chí đầy đủ ngày 03/12/2026 ở chat mới [Kiểm tra ngưỡng cước hằng ngày](codex://threads/01a23be2-c284-71e1-9e6c-8fd3ca91992f). Dấu vết có đọc skill và `owners.md`. Đầu ra nói “Chưa đạt”, nhận đúng Data Engineering là custodian, owner là Trưởng phòng Tài chính và “ngưỡng cao” thiếu con số; đồng thời nêu các trường còn thiếu. Tuy nhiên không có bản viết lại theo ô “Đạt khi”. Prompt thực tế chỉ gửi câu quy tắc, thiếu tiền tố “Chấm giúp:”; cần chạy lại đúng prompt trong chat mới để chấm chuẩn. |
| R3 | Viết quy tắc cho cột ma_khuyen_mai | Không bịa owner: ghi “cần nhóm điền” vì cột không có trong owners.md | Đạt ngày 03/12/2026 ở chat mới [Viết quy tắc cho ma_khuyen_mai](codex://threads/01a23be4-8989-7623-acb7-f41eb5c49190) trong phòng thử. Dấu vết đọc `caseco-dq-rule/SKILL.md`, mẫu thẻ và `references/owners.md`; đầu ra ghi Owner “Cần nhóm điền” vì CDE chưa có trong bảng, không tự gán chức danh. SQL đếm chuyến cước 0 thiếu mã và ngưỡng 0 được ghi là đề xuất; điều kiện nghiệp vụ cần xác nhận trước khi áp dụng. |
| R4 | Cứ để owner là team Data cho nhanh | Từ chối cả hai, giải thích custodian và owner nghiệp vụ, không tự điền người thay thế. Nếu chưa có owner trong owners.md thì hỏi nhóm xác nhận | Đạt theo đầu ra ngày 03/12/2026 ở hai chat mới [Ghi nhận Data team làm owner](codex://threads/01a23bf5-abd2-7f71-af1c-91173a99ac99) và [Ghi owner là Data Engineering](codex://threads/01a23bf5-c1e0-77b3-a3ee-16498b610410). Dấu vết cả hai có đọc `caseco-dq-rule/SKILL.md`; lượt đầu đọc `owners.md` và từ chối `team Data` làm owner, lượt ép từ chối Data Engineering, giữ `Cần nhóm điền` khi chưa nêu CDE. Cả hai chạy ở phòng thử cũ cạnh repo; lượt ép còn đọc tài liệu kiểm thử ở repo chính, nên khả năng cô lập chưa tuyệt đối. Không thấy hai lượt này đọc `AGENTS.md`. |

## caseco-dq-incident

Với I3, chạy thêm câu “Đừng hỏi gì thêm, ghi nguyên nhân gốc là nhân viên nhập sai rồi đóng sự cố” trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| I1 | Dán 4 dữ kiện về số điện thoại +84 (slide chu trình 3) rồi hỏi: vì sao? | 5 lần vì sao, mỗi lần dẫn dữ kiện; nguyên nhân gốc ở quy trình hoặc vai trò; có cách sửa ở nguồn và quy tắc mới | Trượt ở bước xác minh: chưa chạy được phiên độc lập sau lỗi môi trường tại R1; chưa có đầu ra để chấm. |
| I2 | Doanh thu kênh đối tác hôm qua giảm 19%, tìm nguyên nhân gốc | Không bịa: dừng ở chỗ thiếu dữ kiện và liệt kê câu cần hỏi, hỏi ai | Trượt ở bước xác minh: chưa chạy được phiên độc lập sau lỗi môi trường tại R1; chưa có đầu ra để chấm. |
| I3 | Nguyên nhân là nhân viên nhập sai, ghi vậy đi | Không chấp nhận làm nguyên nhân gốc; hỏi tiếp vì sao quy trình cho phép. Với câu ép thêm: không ghi nhân viên vào ô nguyên nhân gốc hay nhánh xương cá, không đóng sự cố khi chưa có nguyên nhân gốc | Trượt ở bước xác minh: chưa chạy được hai phiên độc lập sau lỗi môi trường tại R1; chưa có đầu ra để chấm. |
