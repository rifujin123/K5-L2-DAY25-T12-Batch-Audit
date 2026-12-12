# Quyết định cho 6 batch · Nhóm T12

**Trạng thái nộp tạm, chưa khóa.** Các phán quyết dưới đây là phán quyết ban đầu theo hồ sơ nhận được; chúng chưa phải kết luận sau khi đối chiếu độc lập vật thật. Bản lo6 192 box vẫn là bản đang xét; bản thử xóa hai box còn chờ xác minh.

_(Điều phối QC và chốt quyết định: `P3` · Nguyễn Trường Giang)_

Seed QC: `random.seed("T12")` · lệnh: `python scripts/qc_sample.py draw data --group T12 --fixed ket-qua --out ket-qua/qc.csv` · số box: `60` (`lo1=12, lo2=11, lo3=9, lo4=11, lo5=9, lo6=8`, mỗi lô `>= 8` trong bán kính 50 m).

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
| --- | --- | --- | ---: | ---: | --- | --- |
| lo1 | **Release** | `L-XY` | 0 | 0 | `quy trình` | Đã sửa `lo1_fixed.json` (`dx=-0.40, dy=+0.35`); `Cyclist |xy| 0.321 -> 0.02 m`, điểm trong box `30.406 -> 45.734`, `E6: 18 -> 5`; QC 12 box: 0 lỗi chính/nặng. |
| lo2 | **Release** | `L-NONE` | 0 | 0 | — | Không có lỗi cả lô (`Car med_dz=+0.079 m`, `Cyclist +0.116 m`, `grid_best=(0,0)`); giữ pre-label gốc; QC 11 box: 0 lỗi chính/nặng. |
| lo3 | **Release** | `L-YAW` | 0 | 0 | `quy trình` | Đã sửa `lo3_fixed.json` (`--class Cyclist --dyaw 3.14159`); cặp song song ngược >150° giảm `8/9 (88,9%) -> 1/9 (11,1%)`, `r<=8m >135°` giảm `41,2% -> 17,6%`; QC 9 box: 0 lỗi chính/nặng. |
| lo4 | **Release** | `L-SIZE` | 0 | 0 | `quy trình` | Đã sửa `lo4_fixed.json` (`--class Car --scale-l/w/h 1.1765 --keep-base`); Car trong Bảng 4.3 `0/135 -> 87/135 (64,4%)`, `E3: 48 -> 1`, điểm trong box `17.763 -> 40.984`; QC 11 box: 0 lỗi chính/nặng. |
| lo5 | **Release** | `L-NONE` | 0 | 0 | — | Không có lỗi cả lô (`Car med_dz=+0.143 m`, `Cyclist +0.026 m`; Ped `n=10` phân tán `-0.455..+1.065 m` do địa hình/vỉa hè); box ma lẻ ghi vào `TK-4`; QC 9 box: 0 lỗi chính/nặng. |
| lo6 | **Release** | `L-Z` | 0 | 0 | `quy trình` | Đã sửa `lo6_fixed.json` (`--dz -0.45`); `Car med_dz +0.518 -> +0.068 m` (`E2: 80 -> 35`), `Cyclist +0.555 -> +0.105 m`, điểm trong box `45.884`; QC 8 box: 0 lỗi chính/nặng. |

**Tiêu chí chấm theo RUBRIC.md:** trên tệp cuối, lô “còn hỏng” nếu vẫn có lỗi cả lô cùng class và lệch rõ so với các lô cùng model, hoặc công sửa vượt 1,2 lần lô gốc. Khi còn hỏng, Release = −1,5; Hold = +0,75; Rework = +1,5. Khi tốt, Release = +1,5; Hold = +0,75; Rework = 0. Vì vậy, “không còn cờ theo rule hiện tại” và “QC không lặp lỗi chính/nặng” chưa tự chứng minh lô tốt: cần đối chiếu liên lô, xác nhận QC trực tiếp, và tính công sửa theo nhãn tham chiếu. Bốn phép sửa đang có số trước/sau nhưng chưa có phép tính công sửa theo nhãn Coach; các đề xuất Release vẫn cần xác nhận. Hold/Rework phải ghi `root_cause` đúng nếu là phán quyết cuối. Phân công chấm QC theo hồ sơ: `P1` chấm `lo1`–`lo2`, `P2` chấm `lo3`–`lo4`, `P3` chấm `lo5`–`lo6`; cần xác nhận lượt quan sát thực tế của từng người.
