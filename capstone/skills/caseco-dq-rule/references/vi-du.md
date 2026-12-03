# Ví dụ chấm quy tắc

## Chưa đạt: “Giá cước phải chính xác.”

Chưa nêu CDE và phạm vi, ngưỡng bằng số, cách đo, owner, quyết định phục vụ và việc làm khi trượt. Cần hỏi những phần này trước khi viết lại. Giá trị thấp như 47 VND là nghi vấn cần đối soát, chưa tự kết luận là tiền sai.

## Chưa đạt: “Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao.”

“Ngưỡng cao” không phải con số. Data Engineering là custodian, không phải owner nghiệp vụ. Với `chuyen_di.gia_cuoc_vnd`, tra đúng chức danh owner trong `references/owners.md` và ghi rõ ngưỡng nào mới là đề xuất cần duyệt.

## Ví dụ đủ trường: thiếu cước chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `hoan_thanh` |
| Ngưỡng | Đề xuất 0 chuyến thiếu cước mỗi lần trích |
| Đo bằng | Đếm dòng vi phạm bằng SQL bên dưới trước khi tổng hợp |
| Owner | Trưởng phòng Tài chính |
| Khi trượt | Đề xuất mở sự cố mức 1; Chuyên viên đối soát cước kiểm tra nguồn |
| Phục vụ quyết định | Tổng doanh thu và đối soát cước của Tài chính |

```sql
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (gia_cuoc_vnd IS NULL OR trim(gia_cuoc_vnd) = '');
```

Ngưỡng và mức sự cố trong ví dụ là phương án cho bài CaseCo, cần owner nghiệp vụ xác nhận trước khi áp dụng vận hành.
