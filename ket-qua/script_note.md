# Ghi chú script · Nhóm T12

_(Phụ trách script: `P1` · Nguyễn Viết Quang)_

1. **Quy tắc đo cả batch bắt được gì, với ngưỡng nào:**
   - `batch_rule_base` (**`L-Z`**): đo trung vị độ lệch đáy box so với mặt đất quanh box `(z − h/2) − ctx.ground_z(box)` theo từng class (`n >= 10`), cảnh báo khi `|med_dz| > 0.30 m` **và** tối thiểu `70%` box lệch cùng chiều `> 0.25 m`. Bắt trúng **`lo6: L-Z`** (`Car med_dz=+0.518 m`, `Cyclist +0.555 m`); sau sửa `--dz -0.45` không còn cờ.
   - `batch_rule_size` (**`L-SIZE`**): đo tỉ lệ box ngoài Bảng 4.3 (`out43_share > 0.80`) và tỉ lệ cờ `E3` vượt 15% (`e3_share > 0.30`, `n >= 10`). Bắt trúng **`lo4: L-SIZE`** (`Car out43 = 1.000`, `e3 = 0.356`, trung vị `3.54 × 1.49 × 1.27 m`); sau sửa `scale = 1.1765 --keep-base` giảm xuống `out43 = 0.356`, `e3 = 0.007`.
   - `batch_rule_xy` (**`L-XY`**): đo độ lớn vectơ lệch ngang `|(med_dx, med_dy)|` giữa trung vị điểm trong box (`ctx.points_in`, `>= 5` điểm) và tâm box trên `Cyclist` (`n >= 10`, ngưỡng `> 0.25 m`). Bắt trúng **`lo1: L-XY`** (`Cyclist |xy| = 0.321 m`, `dx = -0.213`, `dy = +0.240`); sau sửa `--dx -0.40 --dy 0.35` hết cờ.
   - `batch_rule_yaw` (**`L-YAW`**): ghép cặp `Cyclist`–`Car` song song cùng phía làn trong `12 m` (`n >= 8`, lệch `yaw < 30°` hoặc `> 150°`), cảnh báo khi tỉ lệ ngược hướng `> 150°` đạt `>= 70%` (kèm báo cáo `r <= 8 m`). Bắt trúng **`lo3: L-YAW`** (`8/9 = 88.9%` ngược hướng); sau sửa `--class Cyclist --dyaw 3.14159` giảm còn `1/9 = 11.1%`.
   - Tổng kết: trước sửa cảnh báo 4 lô trong bộ dữ liệu (`lo1:L-XY`, `lo3:L-YAW`, `lo4:L-SIZE`, `lo6:L-Z`, `516` cờ box), không báo nhầm `lo2` và `lo5`. Sau sửa (`batch_report_sau_sua.json`): `0` lô có cờ, giảm xuống `395` cờ box.

2. **Cảnh báo nhầm đã thấy (batch nào, vì sao):**
   - **Bản starter `batch_rule_base` (so với `REF_BASE` cố định):** cảnh báo nhầm **`L-Z` trên `lo1`, `lo3`, `lo4`** vì cao độ mặt đường từng cảnh khác nhau và Cyclist/Pedestrian có độ lệch tự nhiên so với mốc cố định; đổi sang đo `base(box) - ctx.ground_z(box)` khắc phục hoàn toàn.
   - **`lo5` Pedestrian (`n = 10`):** `med_dz = +0.494 m` dễ bị cảnh báo nhầm `L-Z` nếu chỉ dùng ngưỡng trung vị, nhưng thực tế độ lệch phân tán rộng từ `-0.455 m` đến `+1.065 m` (4/10 âm, chỉ 6/10 cùng chiều `> +0.25 m`) do người đứng trên vỉa hè/bậc cao. Thêm điều kiện đồng nhất chiều `>= 70%` giúp loại bỏ cảnh báo nhầm này.
   - **`lo2` và `lo6` Car ở chỉ số `|xy|`:** `Car` có `med_xy_mag = 0.555 m` (`lo2`) và `0.372 m` (`lo6`) dù không bị lệch ngang (`grid_best = (0, 0) 1.00x`), nguyên nhân là hiệu ứng tự che khuất LiDAR (tia chỉ quét mặt gần thân xe làm lệch tâm điểm theo trục dọc `du`). Chuyển tiêu chí kích hoạt `L-XY` sang `Cyclist` (vẫn ghi số `Car` vào `evidence`) loại hoàn toàn cảnh báo nhầm.

3. **Thứ script không bắt được và cách nhóm bù bằng cách mở box:**
   - **Lỗi thiếu box (`E5`), sai class (`E4`), đánh dấu che khuất (`E8`)** và phân biệt **box ma (`E6`)** với vật thật bị che/ở xa có `< 5` điểm LiDAR: script không có nhãn chuẩn nên chỉ dùng `rule_points` để khoanh vùng nghi ngờ, rồi mở CVAT (point cloud + 7 ảnh camera) để xác nhận và ghi phiếu lỗi model.
   - **Đầu–đuôi thật của `Cyclist` (`E1` / `L-YAW`)**: LiDAR đối xứng trước–sau trên xe đạp/xe máy, nên cặp `Cyclist`–`Car` chỉ là dấu hiệu thống kê; nhóm mở box xem ảnh camera ở Vòng 2 (`lo3`) và Vòng 3 để xác nhận hướng thật trước khi chốt bản sửa.
   - **Class mẫu rất nhỏ (`Bus n=2`, `Truck n=8` ở `lo2`; `Pedestrian n=5..9` ở 4 lô)**: dưới ngưỡng thống kê của script, nhóm bù bằng lượt soi ngẫu nhiên Vòng 2/3 và mẫu QC 60 box ở T6.


## Rà soát khi nộp tạm ngày 11/12/2026

- P1 đã chạy lại báo cáo trước/sau trên đủ sáu lô và kiểm import CVAT. Mã script hiện tại do P3 đưa lên trong commit 35602f4; phần P1 trong phiên này là tái lập và rà soát.
- Chưa đối chiếu đáp án Coach để xác nhận độ chính xác phát hiện cả lô. Kết quả tái lập là 516 → 395 dòng cờ và bốn → không cảnh báo cấp lô.
- Code H1–H4 khác audit plan ở điều kiện so liên lô, ngưỡng size/XY và cách ghép cặp yaw. Mục này còn cần thống nhất với P3 và cập nhật theo kết quả kiểm tra.
- Việc phân biệt box ma với vật thật bị che cần quan sát. Hai box pp_id 818/828 đã có bản thử xóa tại máy nhưng chưa được chấp nhận vào bộ nhãn nộp tạm.

- Đã bổ sung `median_base_<class>` vào evidence của rule độ cao để giữ giao diện số liệu cho công cụ cũ; báo cáo trước/sau đã được tạo lại từ code này.
