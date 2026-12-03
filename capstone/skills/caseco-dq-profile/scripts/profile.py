#!/usr/bin/env python3
"""Lập hồ sơ chất lượng cho file chuyến đi CaseCo (và file thanh toán nếu có), theo sáu chiều.

Cách chạy:
  python3 scripts/profile.py chuyen_di.csv [--thanh-toan thanh_toan.csv] [--ngay-trich "2026-11-30 06:00"] [--tre-gio 2]
In ra: số dòng, hồ sơ từng cột, và danh sách phát hiện (dòng, chiều, mức, mô tả).
Mức: LOI = vi phạm chắc chắn; NGHI_VAN = cần nghiệp vụ xác nhận.
Chỉ dùng thư viện chuẩn của Python. Không sửa file đầu vào."""
import argparse, csv, re
from collections import Counter, defaultdict
from datetime import datetime

KENH = {"ung_dung", "doi_tac", "doanh_nghiep"}
TRANG_THAI = {"hoan_thanh", "huy"}
DON_VI = {"VND": 1, "nghin_VND": 1000}
TX = re.compile(r"^TX\d{4}$")
FMT = ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%d/%m/%Y %H:%M")


def ts(s):
    for f in FMT:
        try:
            return datetime.strptime(s.strip(), f)
        except ValueError:
            pass
    return None


def so(s):
    try:
        return int(float(s))
    except (TypeError, ValueError):
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chuyen_di")
    ap.add_argument("--thanh-toan")
    ap.add_argument("--ngay-trich", help="mặc định: ghi_nhan_luc lớn nhất trong file")
    ap.add_argument("--tre-gio", type=float, help="ngưỡng kịp thời đã được nghiệp vụ xác nhận; bỏ qua nếu chưa có")
    a = ap.parse_args()

    rows = list(csv.DictReader(open(a.chuyen_di, encoding="utf-8-sig")))
    cols = rows[0].keys() if rows else []
    if "thanh_toan_id" in cols and "dat_luc" not in cols:
        ap.error("đầu vào thứ nhất là bảng thanh toán; cần file chuyến đi để lập hồ sơ và đối chiếu")
    out = []  # (dòng, chiều, mức, cột, mô tả)

    def add(line, chieu, muc, cot, mo_ta):
        out.append((line, chieu, muc, cot, mo_ta))

    ghi = [ts(r.get("ghi_nhan_luc", "")) for r in rows if r.get("ghi_nhan_luc")]
    trich = ts(a.ngay_trich) if a.ngay_trich else (max(g for g in ghi if g) if ghi else None)

    print(f"# Hồ sơ: {a.chuyen_di}")
    print(f"Số dòng: {len(rows)} · Thời điểm trích dùng để so: {trich:%Y-%m-%d %H:%M}" if trich else f"Số dòng: {len(rows)}")
    if "ghi_nhan_luc" not in cols:
        print("Không đo được kịp thời của chuyến đi: thiếu cột ghi_nhan_luc.")
    print("\n## Hồ sơ cột")
    print("| cột | rỗng | số giá trị khác nhau | min | max |")
    print("|---|---|---|---|---|")
    for c in cols:
        v = [r[c] for r in rows]
        ne = [x for x in v if x.strip()]
        nums = [so(x) for x in ne if so(x) is not None]
        mn, mx = (min(nums), max(nums)) if nums and len(nums) == len(ne) else (min(ne, default=""), max(ne, default=""))
        print(f"| {c} | {len(v) - len(ne)} | {len(set(ne))} | {mn} | {mx} |")

    seen = {}
    for i, r in enumerate(rows, start=1):
        g = lambda k: (r.get(k) or "").strip()
        xong = g("trang_thai") == "hoan_thanh"
        # Duy nhất
        cid = g("chuyen_id")
        if cid and cid in seen:
            add(i, "Duy nhất", "LOI", "chuyen_id", f"{cid} trùng với dòng {seen[cid]}")
        elif cid:
            seen[cid] = i
        tx = g("tai_xe_id")
        if tx and not TX.match(tx):
            add(i, "Hợp lệ", "LOI", "tai_xe_id", f"{tx} không đúng mẫu TX + 4 số; chưa đủ căn cứ kết luận trùng tài xế")
        # Hợp lệ
        if "kenh" in r and g("kenh") not in KENH:
            add(i, "Hợp lệ", "LOI", "kenh", f"'{g('kenh')}' ngoài danh sách {sorted(KENH)}")
        if "trang_thai" in r and g("trang_thai") not in TRANG_THAI:
            add(i, "Hợp lệ", "LOI", "trang_thai", f"'{g('trang_thai')}' ngoài danh sách {sorted(TRANG_THAI)}")
            xong = g("trang_thai").replace(" ", "_") == "hoan_thanh"
        gia = so(g("gia_cuoc_vnd"))
        if gia is not None and gia < 0:
            add(i, "Hợp lệ", "LOI", "gia_cuoc_vnd", f"giá cước âm ({gia})")
        dat, ket, gn = ts(g("dat_luc")), ts(g("ket_thuc_luc")), ts(g("ghi_nhan_luc"))
        if ket and gn and ket > gn:
            add(i, "Hợp lệ", "LOI", "ket_thuc_luc", "thời điểm kết thúc sau thời điểm ghi nhận")
        if ket and trich and ket > trich:
            add(i, "Hợp lệ", "LOI", "ket_thuc_luc", f"{g('ket_thuc_luc')} ở tương lai so với lúc trích")
        # Đầy đủ
        if xong:
            for c in ("gia_cuoc_vnd", "tai_xe_id", "ket_thuc_luc"):
                if c in r and not g(c):
                    add(i, "Đầy đủ", "LOI", c, f"chuyến hoàn thành thiếu {c}")
        # Chính xác
        if gia is not None and 0 < gia < 5000:
            add(i, "Chính xác", "NGHI_VAN", "gia_cuoc_vnd", f"giá {gia} quá nhỏ; nhiều khả năng ghi theo nghìn đồng ({g('doi_tac_id') or g('kenh')})")
        if gia == 0 and xong:
            if g("ma_khuyen_mai"):
                add(i, "Chính xác", "GHI_CHU", "gia_cuoc_vnd", f"giá 0 có mã {g('ma_khuyen_mai')}: có vẻ hợp lệ, không tính là lỗi")
            else:
                add(i, "Chính xác", "NGHI_VAN", "gia_cuoc_vnd", "giá 0 không có mã khuyến mãi")
        # Nhất quán
        if dat and ket and ket < dat:
            add(i, "Nhất quán", "LOI", "ket_thuc_luc", f"kết thúc {g('ket_thuc_luc')} trước lúc đặt {g('dat_luc')}")
        # Kịp thời
        moc = ket or dat
        if gn and moc:
            bao_cao_sau = moc.replace(hour=6, minute=0, second=0, microsecond=0)
            if bao_cao_sau <= moc:
                from datetime import timedelta
                bao_cao_sau += timedelta(days=1)
            if gn > bao_cao_sau:
                add(i, "Kịp thời", "LOI", "ghi_nhan_luc", f"ghi nhận sau kỳ báo cáo {bao_cao_sau:%Y-%m-%d %H:%M}")
            elif a.tre_gio is not None and (gn - moc).total_seconds() > a.tre_gio * 3600:
                add(i, "Kịp thời", "LOI", "ghi_nhan_luc", f"vào kho trễ {(gn - moc).total_seconds() / 3600:.1f} giờ (ngưỡng đã xác nhận {a.tre_gio:g} giờ)")

    if a.thanh_toan:
        tts = list(csv.DictReader(open(a.thanh_toan, encoding="utf-8-sig")))
        gia_theo = {}
        for r in rows:
            gia_theo.setdefault(r.get("chuyen_id", ""), so(r.get("gia_cuoc_vnd")))
        for j, t in enumerate(tts, start=1):
            dv = (t.get("don_vi") or "").strip()
            st = so(t.get("so_tien"))
            if dv not in DON_VI:
                add(f"TT:{j}", "Hợp lệ", "LOI", "don_vi", f"đơn vị '{dv}' ngoài miền cho phép")
                continue
            paid_at = ts(t.get("thoi_diem") or "")
            if paid_at and trich and paid_at > trich:
                add(f"TT:{j}", "Hợp lệ", "LOI", "thoi_diem", "thời điểm thanh toán sau lúc trích")
            g0 = gia_theo.get(t.get("chuyen_id"))
            if g0 is not None and st is not None:
                tien_vnd = st * DON_VI[dv]
                if abs(tien_vnd - g0) > max(20000, g0 * 0.5):
                    add(f"TT:{j}", "Chính xác", "NGHI_VAN", "so_tien", f"{t.get('chuyen_id')}: sau quy đổi {tien_vnd} VND lệch giá cước {g0} VND; cần kiểm phí và ưu đãi")

    print("\n## Phát hiện theo chiều")
    c = Counter((x[1], x[2]) for x in out)
    for chieu in ["Chính xác", "Đầy đủ", "Nhất quán", "Kịp thời", "Duy nhất", "Hợp lệ"]:
        print(f"- {chieu}: {c[(chieu, 'LOI')]} lỗi, {c[(chieu, 'NGHI_VAN')]} nghi vấn")
    print("\n## Chi tiết (số dòng dữ liệu, không tính dòng tiêu đề; TT: là file thanh toán)")
    print("| dòng | chiều | mức | cột | mô tả |")
    print("|---|---|---|---|---|")
    for x in out:
        print("| " + " | ".join(str(v) for v in x) + " |")


if __name__ == "__main__":
    main()
