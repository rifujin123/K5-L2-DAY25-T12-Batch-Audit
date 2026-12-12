# Pre-label có tiết kiệm công không · Nhóm T12

_(Phụ trách T1: `P2` · Lê Tuấn Khôi. Trạng thái nộp tạm ngày 12/12/2026: phép đo Day 24 theo yêu cầu T1 chưa có trong repo; không điền số từ một frame khác hoặc suy từ tổng lô.)_

**Còn thiếu:** P2 cần chọn frame Day 24 đã dùng trong nhóm, lấy đúng `t1_pre.csv`, bản sửa của người gán và `local/day24_v1.csv` làm nhãn tham chiếu; sau đó chạy ba lệnh `prelabel.py cost` theo `ngay-25/lab-25.md` và ghi lại số đo, nguồn tệp, frame. Báo cáo Day 24 hiện có nêu tổng L1 `11,5/80` công (tiết kiệm `85,6%`) từ `gold_report.md`, nhưng con số tổng này **không thay thế phép đo ba cặp trên cùng một frame** mà T1 yêu cầu.

Frame Day 24 cần đo: _(P2 điền)_ · CSV trước: _(đường dẫn)_ · CSV sau: _(đường dẫn)_ · nhãn tham chiếu: _(đường dẫn)_ · lệnh chạy: _(ghi lệnh)_

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
| --- | ---: | ---: | ---: | ---: | ---: |
| pre-label → bản bạn sửa | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ |
| pre-label → Day 24 v1 | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ |
| bản bạn sửa → Day 24 v1 | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ | _(chưa chạy)_ |

Vẽ mới toàn bộ tốn `1 × số box`. Tỷ lệ tiết kiệm trên frame Day 24: _(chưa tính; điền sau khi có ba phép đo)_ .

Một lỗi `checks.py` bắt được: `E2` / `E3` (box lơ lửng hoặc kích thước ngoài Bảng 4.3) · Một lỗi nó bỏ sót: `E1` (ngược hướng đầu–đuôi Cyclist) và `E5` (vật bị che model không vẽ box).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
| --- | --- | --- | ---: | --- |
| `<sSSfII>` | `p1` | Car | `> 0.70` | Gần (< 15 m), cụm điểm dày, kích thước nằm gọn trong Bảng 4.3 |
| `<sSSfII>` | `p2` | Car | `> 0.65` | Đáy box sát mặt đường, hướng khớp làn xe trên ảnh camera |
| `<sSSfII>` | `p3` | Cyclist | `> 0.55` | Rõ cụm điểm người + xe ở tầm trung, không bị che |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
| --- | --- | --- | ---: | --- |
| `<sSSfII>` | `p8` | Car | `< 0.25` | Ở xa (> 30 m), rất ít điểm LiDAR, nghi box ma (`E6`) |
| `<sSSfII>` | `p9` | Cyclist | `< 0.30` | Cụm điểm đối xứng, dễ ngược hướng (`E1`) nếu chưa xem ảnh camera |
| `<sSSfII>` | `p10` | Pedestrian | `< 0.30` | Dễ nhầm cột/vật ven đường hoặc lệch cao độ trên vỉa hè |

Tôi tin model ở **Car tầm gần–trung (`< 25 m`) có `pp_score > 0.6` và không bị che** vì kích thước và tâm box bám sát cụm điểm LiDAR, chỉ cần chỉnh nhẹ thay vì vẽ lại từ đầu.
