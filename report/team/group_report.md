# Báo cáo nhóm Day 25 · Nhóm T12

**Bản nộp tạm, rà lại theo rubric ngày 12/12/2026.** Số liệu dưới đây được tái lập từ code và hồ sơ nhóm. Các đề xuất Release và kết quả chấm QC đang chờ nhóm xác nhận quan sát trực tiếp. Báo cáo cá nhân P2/P3 và kết quả chất vấn còn cần bổ sung.

- **Thành viên:** Nguyễn Viết Quang (`P1`), Lê Tuấn Khôi (`P2`), Nguyễn Trường Giang (`P3`)
- **Ngân sách theo nhật ký đã nhận:** `36 / 40` lượt (`6` lượt/lô: 4 Vòng 2 + 2 Vòng 3; mỗi thành viên `12` lượt; dư `4` lượt dự phòng) — xem [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv).

## 1. Tóm tắt kết quả 6 lô

| Lô | Chẩn đoán | Phạm vi | Phép sửa đã áp dụng | Tệp cuối | QC ghi trong CSV (`seed="T12"`) | Đề xuất hiện có |
| --- | --- | --- | --- | --- | --- | --- |
| `lo1` | `L-XY` | Toàn lô (`220` box) | `--dx -0.40 --dy 0.35` (`P2` sửa, `P3` xác minh) | `lo1_fixed.json` | 12 box · 0 lỗi chính/nặng | **Release** |
| `lo2` | `L-NONE` | — | Giữ nguyên (`P2` soi, `P3` xác minh) | *(bản gốc)* | 11 box · 0 lỗi chính/nặng | **Release** |
| `lo3` | `L-YAW` | `Cyclist` (`38` box) | `--class Cyclist --dyaw 3.14159` (`P3` sửa, `P1` xác minh) | `lo3_fixed.json` | 9 box · 0 lỗi chính/nặng | **Release** |
| `lo4` | `L-SIZE` | `Car` (`135` box) | `--class Car --scale-l/w/h 1.1765 --keep-base` (`P3` sửa, `P1` xác minh) | `lo4_fixed.json` | 11 box · 0 lỗi chính/nặng | **Release** |
| `lo5` | `L-NONE` | — | Giữ nguyên (`P1` soi, `P2` xác minh; 1 `E6` lẻ ghi `TK-4`) | *(bản gốc)* | 9 box · 0 lỗi chính/nặng | **Release** |
| `lo6` | `L-Z` | Toàn lô (`192` box) | `--dz -0.45` (`P1` sửa, `P2` xác minh) | `lo6_fixed.json` | 8 box · 0 lỗi chính/nặng | **Release** |

## 2. Dẫn tới bằng chứng

- Kế hoạch & ngân sách (`P3`): [ket-qua/audit_plan.md](../../ket-qua/audit_plan.md)
- Script & báo cáo trước/sau sửa (`P1`): [src/batch_checks.py](../../src/batch_checks.py), [ket-qua/batch_report.json](../../ket-qua/batch_report.json), [ket-qua/batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [ket-qua/script_note.md](../../ket-qua/script_note.md)
- Nhật ký mở box, sửa lô, T1 & lỗi model (`P2`): [ket-qua/prelabel_report.md](../../ket-qua/prelabel_report.md), [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv), [ket-qua/fix_log.csv](../../ket-qua/fix_log.csv), [ket-qua/model_defect_report.md](../../ket-qua/model_defect_report.md), [ket-qua/tickets/TK-1.md](../../ket-qua/tickets/TK-1.md)–[TK-4.md](../../ket-qua/tickets/TK-4.md)
- QC & quyết định (`P3`): [ket-qua/qc.csv](../../ket-qua/qc.csv), [ket-qua/decision.md](../../ket-qua/decision.md), [ket-qua/diagnosis.json](../../ket-qua/diagnosis.json)


## 3. Kết quả rà soát phục vụ nộp tạm

- Đã chạy lại trên đủ sáu lô. Báo cáo trước sửa và flags khớp hồ sơ nhóm, có 516 dòng cờ và bốn cảnh báo cấp lô. Sau sửa còn 395 dòng cờ, không còn rule cấp lô kích hoạt.
- Báo cáo kiểm import CVAT từ máy Quang đối chiếu task 8/9/10/11 với JSON của lo1/lo3/lo4/lo6. Đủ 220/183/170/192 box, khớp frame và hình học.
- Phép chiếu camera cần dùng đúng hệ tọa độ với hiệu chuẩn. Ảnh camera lệch cần được đối chiếu với point cloud và phép chiếu trước khi thay tọa độ cả lô. Nguyên nhân của lớp hiển thị camera trong CVAT còn cần kiểm tra.
- Có 19 box dưới năm điểm LiDAR trên bốn lô fixed trong bán kính 50 m. Đây là các trường hợp cần xem thêm, nhất là vật bị che.
- Đã thử xóa pp_id 818 và 828 của lo6/s04f47 thành bản local 190 box. Vùng box 828 trên cam03 có xe trắng nên chưa đủ bằng chứng xác nhận xóa. **Bản nộp tạm sử dụng lo6_fixed.json 192 box** đang khớp bộ QC hiện có.

## 4. Việc còn thiếu trước khi chốt

- Thành viên xác nhận trực tiếp các lượt audit và QC mang mã vai của mình. Mức 36/40 và 60 dòng QC ở trên là số trong CSV đã nhận. Cần ghi bổ sung lượt thực tế nếu có.
- Code hiện đã so liên lô và ghi rõ guard/cờ phụ; H4 đăng ký ở lo3 chưa đạt nhưng chỉ số phụ phát hiện `8/9`. Điều chỉnh có trong change log. Còn cần Coach đối chiếu mã và xác nhận box trên CVAT.
- Chốt các trường hợp nghi box dư, cập nhật nhãn và chấm lại QC nếu đổi hình học file cuối.
- P2/P3 hoàn thiện báo cáo cá nhân. Từng người bổ sung phần trải nghiệm và phản biện thực tế trước đợt nộp cuối.

## 5. Đối chiếu với rubric sau khi nhận nhận xét

- **Kế hoạch:** `audit_plan.md` có ngân sách và giả thuyết; đã thêm ghi chú đối chiếu H1–H4 và giới hạn của Git timestamp. Commit có thời gian tạo trước 15:00 không chứng minh được thời điểm push; cần Coach xác nhận nếu chấm theo push.
- **Script/chẩn đoán:** code đã được sửa để so các lô cùng class, lưu evidence cả khi `L-NONE`, và ghi các guard/cờ phụ rõ ràng. Chạy lại cho 516→395 cờ box, bốn lô ứng viên trước và không còn cờ batch sau sửa. `lo3` chỉ đạt chỉ số yaw phụ, chưa đạt H4 đăng ký. Chưa đối chiếu đáp án Coach; không dùng “0 cảnh báo sau sửa” để tự kết luận cả sáu lô tốt.
- **Sửa:** `fix_log.csv` ghi phạm vi, lý do, số đo trước/sau và mẫu xác minh theo hồ sơ. Chưa tính công sửa theo nhãn tham chiếu của Coach, nên chưa thể tính mức giảm công theo công thức rubric.
- **Lỗi model:** đã bổ sung bảng class × khoảng cách × lô và bốn phiếu; đối chiếu Day 24 trong `model_defect_report.md` dùng thống kê Quang L1 (`E8 11/24`, `E2 7/24`; sau vòng 2 `2/80`). Ví dụ theo từng ticket vẫn cần Coach xác nhận khi xem lại.
- **Quyết định/QC:** rubric yêu cầu xét lỗi cả lô còn lại và công sửa so với bản tham chiếu. QC CSV có 60 dòng, nhưng cần xác nhận việc chấm thật và kiểm các box nghi dư; phán quyết hiện là ban đầu, chưa khóa.
- **Slide/phản biện:** PDF có 5 trang và số liệu; cần bổ sung câu trả lời sau chất vấn thực tế, lý do giữ/đổi từng quyết định, và xác nhận từng thành viên trước khi tạo tag nộp cuối.
