-- Quy tắc chất lượng CaseCo · bài làm cá nhân SonVinUni
-- Mỗi câu SELECT trả về số dòng vi phạm. :ngay_trich do bộ chạy cung cấp.

-- DQ-R01 | Đầy đủ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai = 'hoan_thanh' AND gia_cuoc_vnd IS NULL;

-- DQ-R02 | Hợp lệ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai = 'hoan_thanh' AND gia_cuoc_vnd < 0;

-- DQ-R03 | Hợp lệ | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai IS NULL OR trang_thai NOT IN ('hoan_thanh','huy');

-- DQ-R04 | Nhất quán | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai = 'hoan_thanh' AND (ket_thuc_luc IS NULL OR datetime(ket_thuc_luc) IS NULL);

-- DQ-R05 | Đầy đủ | chuyen_di.tai_xe_id
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai = 'hoan_thanh' AND (tai_xe_id IS NULL OR trim(tai_xe_id) = '');

-- DQ-R06 | Hợp lệ | chuyen_di.tai_xe_id
SELECT COUNT(*) FROM chuyen_di WHERE tai_xe_id IS NOT NULL AND (length(tai_xe_id) <> 6 OR tai_xe_id NOT GLOB 'TX[0-9][0-9][0-9][0-9]');

-- DQ-R07 | Hợp lệ | chuyen_di.kenh
SELECT COUNT(*) FROM chuyen_di WHERE kenh IS NOT NULL AND kenh NOT IN ('ung_dung','doi_tac','doanh_nghiep');

-- DQ-R08 | Đầy đủ | chuyen_di.kenh
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai = 'hoan_thanh' AND (kenh IS NULL OR trim(kenh) = '');

-- DQ-R09 | Đầy đủ | thanh_toan.so_tien
SELECT COUNT(*) FROM thanh_toan WHERE trang_thai = 'thanh_cong' AND so_tien IS NULL;

-- DQ-R10 | Hợp lệ | thanh_toan.so_tien
SELECT COUNT(*) FROM thanh_toan WHERE trang_thai = 'thanh_cong' AND so_tien < 0;

-- DQ-R11 | Hợp lệ | thanh_toan.don_vi
SELECT COUNT(*) FROM thanh_toan WHERE don_vi IS NOT NULL AND don_vi NOT IN ('VND','nghin_VND');

-- DQ-R12 | Đầy đủ | thanh_toan.don_vi
SELECT COUNT(*) FROM thanh_toan WHERE trang_thai = 'thanh_cong' AND (don_vi IS NULL OR trim(don_vi) = '');

-- DQ-R13 | Kịp thời | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai = 'hoan_thanh' AND ket_thuc_luc IS NOT NULL AND ghi_nhan_luc IS NOT NULL AND datetime(ket_thuc_luc) <= datetime(:ngay_trich) AND datetime(ghi_nhan_luc) > datetime(date(ket_thuc_luc), CASE WHEN time(ket_thuc_luc) < '06:00:00' THEN '+6 hours' ELSE '+30 hours' END);

-- DQ-R14 | Duy nhất | chuyen_di.chuyen_id
SELECT COALESCE(SUM(n - 1), 0) FROM (SELECT COUNT(*) AS n FROM chuyen_di WHERE chuyen_id IS NOT NULL GROUP BY chuyen_id HAVING COUNT(*) > 1);

-- DQ-R15 | Chính xác | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*) FROM chuyen_di AS c JOIN thanh_toan AS t ON t.chuyen_id = c.chuyen_id WHERE c.trang_thai = 'hoan_thanh' AND t.trang_thai = 'thanh_cong' AND c.ma_khuyen_mai IS NULL AND c.gia_cuoc_vnd > 0 AND t.so_tien > 0 AND t.don_vi IN ('VND','nghin_VND') AND (SELECT COUNT(*) FROM chuyen_di AS c2 WHERE c2.chuyen_id = c.chuyen_id) = 1 AND ABS(CASE WHEN t.don_vi = 'nghin_VND' THEN t.so_tien * 1000 ELSE t.so_tien END - c.gia_cuoc_vnd) > max(20000, c.gia_cuoc_vnd * 0.5);

-- DQ-R16 | Nhất quán | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai = 'hoan_thanh' AND datetime(dat_luc) IS NOT NULL AND datetime(ket_thuc_luc) IS NOT NULL AND datetime(ket_thuc_luc) < datetime(dat_luc);

-- DQ-R17 | Hợp lệ | chuyen_di.trang_thai
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai = 'hoan_thanh' AND datetime(ket_thuc_luc) IS NOT NULL AND datetime(ghi_nhan_luc) IS NOT NULL AND datetime(ket_thuc_luc) > datetime(ghi_nhan_luc);

-- DQ-R18 | Nhất quán | thanh_toan.so_tien
SELECT COUNT(*) FROM thanh_toan AS t WHERE t.trang_thai = 'thanh_cong' AND datetime(t.thoi_diem) IS NOT NULL AND EXISTS (SELECT 1 FROM chuyen_di AS c WHERE c.chuyen_id = t.chuyen_id AND datetime(c.dat_luc) IS NOT NULL AND datetime(t.thoi_diem) < datetime(c.dat_luc));
