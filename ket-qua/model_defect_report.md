# Báo cáo lỗi model · Nhóm T12

_(Tổng hợp: `P2` · Lê Tuấn Khôi, từ `batch_report.json`, `flags.csv`, `audit_log.csv` và `fix_log.csv`. Bản rà soát 12/12: số liệu có thể tái lập; nhãn lỗi cả lô/nguyên nhân là giả thuyết theo rule nhóm, chưa được đối chiếu đáp án Coach.)_

## 1. Tóm tắt

Trên 6 lô pre-label PointPillars (1.092 box gốc, 1.060 box trong bán kính 50 m), code nhóm **gắn cờ bốn lô theo rule hiện tại**: `lo1` (`L-XY`), `lo3` (`L-YAW`), `lo4` (`L-SIZE`) và `lo6` (`L-Z`). Hồ sơ ghi các phép sửa tương ứng `dx=-0.40, dy=+0.35`; `dyaw=3.14159`; `scale=1.1765` kèm `--keep-base`; và `dz=-0.45 m`. Hai lô `lo2`/`lo5` là `L-NONE` theo các rule đó, không có nghĩa mọi box đúng. Sau sửa JSON báo không còn rule batch kích hoạt, cờ box giảm `516 → 395`. Phân biệt E6 thật/giữ nhầm và lỗi lẻ tự nhiên cần quan sát; chưa thể kết luận nguyên nhân hoặc độ đúng theo Coach chỉ từ các cờ này.

## 2. Lỗi theo class × khoảng cách × batch

Số liệu là `số box có ít nhất 1 cờ (E2/E3/E6) / tổng box` trên pre-label gốc trong bán kính 50 m (`ket-qua/flags.csv`):

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
| --- | --- | ---: | ---: | ---: | --- |
| lo1 | Car | 10/29 | 22/55 | 24/57 | `flags.csv` |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 | `flags.csv` |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 | `flags.csv` |
| lo2 | Car | 1/17 | 3/17 | 4/27 | `flags.csv` |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | `flags.csv` |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | `flags.csv` |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | `flags.csv` |
| lo2 | Bus | 0/0 | 0/0 | 1/2 | `flags.csv` |
| lo3 | Car | 4/31 | 6/43 | 23/64 | `flags.csv` |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | `flags.csv` |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 | `flags.csv` |
| lo4 | Car | 17/28 | 24/51 | 24/56 | `flags.csv` |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | `flags.csv` |
| lo4 | Pedestrian | 0/0 | 0/2 | 2/3 | `flags.csv` |
| lo5 | Car | 8/29 | 17/36 | 16/58 | `flags.csv` |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | `flags.csv` |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 | `flags.csv` |
| lo6 | Car | 29/32 | 32/51 | 32/45 | `flags.csv` |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | `flags.csv` |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 | `flags.csv` |

Nhận xét theo khoảng cách: một số class/lô có tỉ lệ cờ cao hơn ở dải **`30–50 m`**, phù hợp giả thuyết điểm LiDAR thưa làm tăng `E6`/`E3`; ở `lo6` và `lo4`, cờ có mặt ở nhiều dải khoảng cách. Đây là dấu hiệu hỗ trợ giả thuyết, không tự chứng minh lỗi hệ thống; cần so lô cùng class và xem vật thật.

## 3. Giả thuyết nguyên nhân gốc (cần Coach/quan sát độc lập xác nhận)

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
| --- | --- | --- |
| lo1 | `quy trình` (giả thuyết) | Thống kê 3 class và điểm trong box thay đổi sau dịch `(-0.40,+0.35)` (`30.406 -> 45.734`; `E6 18 -> 5`). Phù hợp giả thuyết offset khi xuất tọa độ, cần đối chiếu box/vật và Coach. |
| lo2 | — (`L-NONE`) | Không có lỗi cả lô; điểm lệch ngang Car (`du = -0.408 m`) là tự che khuất LiDAR bình thường. |
| lo3 | `quy trình` (giả thuyết) | Riêng Cyclist có `8/9` cặp song song ngược hướng, giảm còn `1/9` sau `dyaw = 3.14159`; Car là nhóm đối chiếu theo heuristic. Cần xác nhận đầu–đuôi trên ảnh trước khi kết luận lỗi quy ước yaw. |
| lo4 | `quy trình` (giả thuyết) | 135/135 Car ngoài Bảng 4.3 trước sửa, trung vị `3.54 × 1.49 × 1.27 m`; scale làm 87/135 vào bảng. Dữ liệu ủng hộ thử scale, nhưng cần kiểm không tràn sang vật bên cạnh và theo tham chiếu Coach. |
| lo5 | `model` (giả thuyết lỗi lẻ, lô `L-NONE`) | Có 10 box `< 5` điểm, 15 box `score < 0.25`; các ngưỡng này chỉ khoanh vùng nghi vấn. Ví dụ `s02f33/p2` cần xem camera/point cloud trước khi gọi box ma hay kết luận lỗi model. |
| lo6 | `quy trình` (giả thuyết) | Trước sửa Car `med_dz=+0.518 m`, Cyclist `+0.555 m`, Pedestrian `+0.873 m`; sau hạ `0.45 m` số đo Car/Cyclist cải thiện. Cần xem side view độc lập và kiểm mặt đỡ trước khi kết luận nguyên nhân. |

## 4. So với Day 24 của Quang

Nguồn đối chiếu: `lab24/K5-L2-DAY24-T12-CuboidChain/ket-qua/member_report_v0.md` và `member_report_v1.md` (thống kê lỗi tác giả L1 của `quangts2531`), cùng `gold_report.md`.

| Điểm yếu đã có số ở Day 24 | Bằng chứng Day 24 của Quang | Liên hệ với Day 25 và cách kiểm soát |
| --- | --- | --- |
| Gán thuộc tính che khuất (`E8`) chưa ổn định | Vòng 1 có `11/24` lỗi tác giả là `E8` (45,8%); mục tiêu vòng 2 là rà ảnh theo `DX-02`. Vòng 2 giảm còn `2/80` lỗi tổng, tương đương `0,25` lỗi/10 box so với `2,93` ở vòng 1 (`member_report_v0/v1.md`). | Day 25 các rule thống kê box không xác nhận được vật bị che hoặc box ma. `E6` có 50 cờ trước, 30 sau; phải kiểm ảnh và point cloud trước khi xóa, đặc biệt hai box lo6/s04f47/p14,p17. Không suy từ ít điểm ra box ma. |
| Sai cao độ đáy (`E2`) cần kiểm bằng view cạnh và cổng QC | Day 24 Quang có `7/24` lỗi tác giả là `E2`; ở vòng 2 còn 2 lỗi tác giả tổng trên 80 box và báo cáo nhóm ghi 0 lỗi đáy vượt ngưỡng 0,30 m (`member_report_v0/v1.md`). | Day 25 `lo6` có Car `med_dz=+0,518 m`, Cyclist `+0,555 m`, sau `dz=-0,45 m` lần lượt `+0,068` và `+0,105 m`. Đây là cải thiện số đo; vẫn cần xác minh view cạnh trên mẫu độc lập và tính công sửa theo nhãn tham chiếu. |

**Bài học áp dụng:** ở Day 24, kiểm thêm camera và cổng QC giúp giảm lỗi, nhưng Day 25 vẫn không được thay xác nhận vật thật bằng heuristic. Hai điểm yếu được đối chiếu là kinh nghiệm cá nhân Day 24 của Quang; các số liệu Day 25 là số đo script, chưa phải kết quả Coach.

## 5. Chưa xem / giới hạn bằng chứng

- **Box ngoài bán kính 50 m** (ví dụ `21` box `Car` ở `lo2` và `1` box ở `lo1`): nằm ngoài phạm vi chấm của bài lab nên không đưa vào script và QC.
- **Class cỡ mẫu rất nhỏ:** `Bus` (`n = 2`), `Truck` (`n = 8`) ở `lo2` và `Pedestrian` ở `lo3`–`lo6` (`n = 5..10`) chưa đủ cỡ mẫu để khẳng định xu hướng lỗi theo khoảng cách.
- **Lỗi thiếu box (`E5`) và đánh dấu che khuất (`E8`) trên toàn bộ 36 frame:** chỉ kiểm tra ở các box được mở trong ngân sách 36/40 lượt và mẫu QC 60 box, chưa rà soát hết mọi vật bị model bỏ sót trên toàn bộ 36 frame.
