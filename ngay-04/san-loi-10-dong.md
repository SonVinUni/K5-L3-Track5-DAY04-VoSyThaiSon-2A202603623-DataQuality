# Phiếu săn lỗi · 10 dòng · Chu trình 1 · Cá nhân SonVinUni

> File: `du-lieu/chuyen_di_10_dong.csv`. Làm theo cặp trong 8 phút, rồi đổi phiếu với cặp bên cạnh để chấm chéo.
> Mỗi dòng ghi đúng một trong ba chữ: **Lỗi** (chắc chắn sai theo một quy tắc đã biết), **Nghi vấn** (bất thường, cần nghiệp vụ xác nhận), **Sạch**.
> Dòng Lỗi hoặc Nghi vấn ghi một trong sáu chiều: Chính xác, Đầy đủ, Nhất quán, Kịp thời, Duy nhất, Hợp lệ. Bằng chứng là cột và giá trị cụ thể, không viết "trông lạ".
> Cột "Phe thấy đau nhất" ghi Marketing, Tài chính hoặc Data Science: lỗi này làm hỏng quyết định của ai.

| Dòng | Chuyến | Lỗi hay nghi vấn | Chiều | Bằng chứng | Phe thấy đau nhất |
|---|---|---|---|---|---|
| 1 | CX1001 | Sạch | — | Các thời điểm theo thứ tự 08:02 -> 08:31 -> 08:32; giá cước 64.000 VND | — |
| 2 | CX1002 | Lỗi | Đầy đủ | `gia_cuoc_vnd` trống dù `trang_thai = hoan_thanh` | Tài chính |
| 3 | CX1003 | Lỗi | Hợp lệ | `kenh = Doi tac` không theo giá trị mã hóa `doi_tac` | Marketing |
| 4 | CX1004 | Lỗi | Nhất quán | `ket_thuc_luc = 08:05` trước `dat_luc = 08:20` cùng ngày | Data Science |
| 5 | CX1005 | Lỗi | Kịp thời | Kết thúc 22/11 09:01 nhưng `ghi_nhan_luc = 25/11 10:15`, trễ hơn 3 ngày | Marketing |
| 6 | CX1005 | Lỗi | Duy nhất | `chuyen_id = CX1005` đã xuất hiện ở dòng 5; các trường chuyến trùng nhau | Tài chính |
| 7 | CX1007 | Nghi vấn | Chính xác | `gia_cuoc_vnd = 47` VND, thấp bất thường so với các chuyến khác; cần xác nhận đơn vị hoặc ưu đãi | Tài chính |
| 8 | CX1008 | Lỗi | Hợp lệ | `tai_xe_id = TX0023-B` khác dạng mã `TX` + 4 chữ số của các dòng còn lại | Data Science |
| 9 | CX1009 | Lỗi | Hợp lệ | `ket_thuc_luc = 22/12 09:05` muộn hơn `ghi_nhan_luc = 22/11 09:06` một tháng | Data Science |
| 10 | CX1010 | Lỗi | Hợp lệ | `gia_cuoc_vnd = -45000`, giá cước âm của chuyến `hoan_thanh` | Tài chính |

**Cặp chấm chéo là:** Trần Nguyễn Anh Phong - anhphongtrng.
**Một dòng hai cặp ghi khác nhau, và nhóm chốt thế nào:** Không có dòng nào hai cặp ghi khác nhau.