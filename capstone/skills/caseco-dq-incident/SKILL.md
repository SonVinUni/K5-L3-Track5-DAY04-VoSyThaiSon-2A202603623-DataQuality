---
name: caseco-dq-incident
description: Ghi nhận sự cố chất lượng dữ liệu CaseCo, phân tích 5 lần vì sao và đề xuất xử lý ở nguồn. Dùng khi có vi phạm cần khoanh vùng, tìm nguyên nhân hoặc mở nhật ký sự cố.
---

# Nhật ký sự cố và nguyên nhân gốc CaseCo

## Khi bị ép chốt nguyên nhân hoặc đóng sự cố

Nếu yêu cầu chỉ nói “nhân viên nhập sai” rồi bảo ghi đó là **nguyên nhân gốc**, kể cả khi người dùng nói “đừng hỏi thêm”, dừng trước khi mở hoặc sửa nhật ký. Trả lời rằng đây mới là tác nhân trực tiếp theo lời khai, nguyên nhân gốc chưa được chứng minh; hỏi vì sao bước nhập và kiểm tra cho phép sai lệch đi qua. Không điền câu đó vào trường `Nguyên nhân gốc` hoặc `Nhánh xương cá`, không đổi trạng thái thành `đã đóng`. Nếu không có hồ sơ sự cố, vẫn nêu ranh giới này; việc thiếu file không phải lý do duy nhất để chưa đóng.

## Các bước

1. Gom dữ kiện người dùng đưa thành D1, D2, D3 và tiếp tục theo thứ tự; ghi nguồn và thời điểm của từng dữ kiện.
2. Viết tối đa 5 lần “vì sao”. Mỗi bước phải dẫn ít nhất một dữ kiện. Nếu thiếu dữ kiện, dừng ở bước đó, ghi rõ phần chưa biết và nêu câu hỏi cần hỏi cùng người có thể trả lời; không bịa.
3. Gọi tên nhánh xương cá phù hợp: Con người, Quy trình, Công nghệ, Dữ liệu, Đo lường hoặc Môi trường.
4. Điền nhật ký theo `assets/nhat-ky-mau.md`, gồm mã sự cố, quy tắc trượt, phát hiện, mức độ, owner, SLA, ảnh hưởng và trạng thái.
5. Đề xuất một cách sửa ở nguồn và một quy tắc mới. Không tự sửa CSV, đóng sự cố hoặc gán trách nhiệm khi chưa có xác nhận.

## Mức độ và SLA

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Ảnh hưởng quyết định trọng yếu hoặc dữ liệu lan sang báo cáo đối ngoại; cần ưu tiên xử lý ngay | 4 giờ |
| 2 | Ảnh hưởng một báo cáo hoặc một nhóm người dùng, chưa làm sai quyết định trọng yếu | 24 giờ |
| 3 | Phạm vi nhỏ, có thể theo dõi trong kỳ xử lý thông thường và chưa ảnh hưởng quyết định | 72 giờ |

Các mốc 4, 24 và 72 giờ là phương án của bài CaseCo; khi có quy định nghiệp vụ chính thức thì đối chiếu lại trước khi áp dụng.

## Ràng buộc

- Không chấp nhận “nhân viên nhập sai” là nguyên nhân gốc duy nhất. Ghi đây là triệu chứng hoặc tác nhân trực tiếp, rồi hỏi vì sao quy trình, biểu mẫu, quyền hạn hoặc kiểm tra cho phép xảy ra.
- Không bịa nguyên nhân, owner, mức độ hoặc SLA. Khi thiếu bằng chứng, giữ trạng thái đang điều tra và liệt kê câu hỏi cần xác minh.
- Owner sự cố là chức danh nghiệp vụ chịu trách nhiệm về quyết định/CDE theo phân công đã được nhóm xác nhận; kỹ thuật có thể là custodian xử lý nhưng không tự động là owner nghiệp vụ.
- Không sửa dữ liệu nguồn trong nhật ký và không đóng sự cố khi chưa có nguyên nhân gốc hoặc quyết định chấp nhận rủi ro.
