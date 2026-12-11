# TEAM · Day 25

- Mã nhóm: T12
- Lớp:

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603056  | Nguyễn Viết Quang | `P1` | Giữ task CVAT `lo1`, `lo2`. Viết `src/batch_checks.py`, chạy báo cáo cho 6 lô trước và sau sửa, ghi trường hợp script cảnh báo nhầm hoặc bỏ sót vào `script_note.md`. |
| 2A202603024  | Lê Tuấn Khôi | `P2` | Giữ task CVAT `lo3`, `lo4`. Đo công sửa trên frame Day 24 và viết `prelabel_report.md`. Tổng hợp `audit_log.csv`, `fix_log.csv`, `model_defect_report.md` và ít nhất 3 phiếu lỗi. |
| 2A202603073 | Nguyễn Trường Giang | `P3` | Giữ task CVAT `lo5`, `lo6`. Chia 40 lượt soi và push `audit_plan.md` trước 15:00. Điều phối QC, chốt quyết định cho 6 lô và phụ trách tag `lock-d25` lúc 17:25, `submit-d25` sau phản biện. |

MSSV của P3 được đối chiếu theo nhánh `2A202603073` và commit `84a4d68` do Giang đưa lên.

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 · Nguyễn Viết Quang | P2 · Lê Tuấn Khôi | P3 · Nguyễn Trường Giang |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | Nguyễn Trường Giang (P3) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | Nguyễn Viết Quang (P1) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | Lê Tuấn Khôi (P2) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | Nguyễn Trường Giang (P3) |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | — |

Làm lô nào thì ngồi máy giữ task của lô đó (xem [RULES](RULES.md)). Máy của Nguyễn Viết Quang giữ dữ liệu đủ 6 lô để chạy script và rút mẫu QC. Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
