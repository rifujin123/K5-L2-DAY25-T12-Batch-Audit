# Kế hoạch kiểm định · Nhóm T12

Nguyễn Trường Giang (P3) phụ trách kế hoạch và ngân sách. T2 dùng số box theo class và danh sách frame từ `check_setup.py --data data --counts` để rà độ phủ. Các giả thuyết dưới đây áp dụng cho từng lô `lo1`–`lo6` và được kiểm tra từ T3.

Kiểm kê T2 từ `check_setup.py --data data --counts`

| Lô | Frame | Car | Truck | Bus | Cyclist | Pedestrian | Tổng box |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lo1 | 6 | 142 | 0 | 0 | 69 | 9 | 220 |
| lo2 | 6 | 82 | 11 | 4 | 34 | 14 | 145 |
| lo3 | 6 | 138 | 0 | 0 | 38 | 7 | 183 |
| lo4 | 6 | 135 | 0 | 0 | 30 | 5 | 170 |
| lo5 | 6 | 123 | 0 | 0 | 49 | 10 | 182 |
| lo6 | 6 | 128 | 0 | 0 | 59 | 5 | 192 |
| **Cộng** | **36** | **748** | **11** | **4** | **279** | **50** | **1.092** |

Các số trên là tổng pre-label trước khi lọc bán kính 50 m. Truck và Bus chỉ xuất hiện ở `lo2`, nên ghi rõ giới hạn khi đối chiếu giữa các lô. Bus có 4 box và Pedestrian ở bốn lô có dưới 10 box, cần lưu ý cỡ mẫu khi đọc cảnh báo.

## 1. Giả thuyết

- **H1 · `L-Z` ở Car, Truck, Bus, Cyclist hoặc Pedestrian.** Nếu khâu đặt box lệch cao độ, đáy box sẽ lệch cùng chiều so với mặt đất quanh vật. Với ít nhất 10 box có ước lượng mặt đất, cảnh báo khi độ lớn của trung vị độ lệch vượt **0,30 m** và trung vị này cách trung vị cùng class của các lô đối chiếu ít nhất **0,20 m**. Bác bỏ ứng viên lỗi cả lô nếu một trong hai ngưỡng không đạt.
- **H2 · `L-SIZE` ở một class.** Một hệ số co giãn sai có thể khiến cùng một chiều dài, rộng hoặc cao của nhiều box vượt khoảng tham chiếu. Với ít nhất 10 box, cảnh báo khi **trên 35%** box có ít nhất một cạnh ngoài Bảng 4.3 và tỉ lệ này cao hơn trung vị cùng class ở các lô đối chiếu ít nhất **20 điểm phần trăm**. Bác bỏ ứng viên nếu một trong hai ngưỡng không đạt. Kiểm tra chiều và phía vượt ngưỡng có lặp lại trước khi kết luận.
- **H3 · `L-XY` ở một class.** Một lỗi tịnh tiến ngang làm tâm các cụm điểm lệch có hướng so với tâm box. Với ít nhất 10 box có ít nhất 5 điểm bên trong, lấy trung vị riêng của hai thành phần lệch x và y. Cảnh báo khi độ lớn của vectơ trung vị vượt **0,30 m**, đồng thời cao hơn trung vị độ lớn của cùng class ở các lô đối chiếu ít nhất **0,15 m**. Bác bỏ ứng viên nếu một trong hai ngưỡng không đạt. Kiểm tra view bên và view trên để loại trường hợp cụm điểm lệch do vật bị che.
- **H4 · `L-YAW` ở Cyclist.** Lỗi quy ước hướng có thể làm nhiều box Cyclist quay ngược đầu. Ghép mỗi Cyclist với Car gần nhất cùng frame trong **8 m**. Với ít nhất 8 cặp, cảnh báo khi **ít nhất 60%** có chênh yaw nhỏ nhất trên đường tròn lớn hơn **135°** và tỉ lệ này cao hơn trung vị các lô đối chiếu ít nhất **25 điểm phần trăm**. Bác bỏ ứng viên nếu một trong hai ngưỡng không đạt. Khi có cảnh báo, dùng ảnh camera để kiểm tra đầu–đuôi của ít nhất 2 box. Cyclist di chuyển ngược chiều Car có thể đúng với cảnh thực tế.

## 2. Thống kê sẽ tính (script)

Đo trên các box trong bán kính ngang 50 m. Báo cỡ mẫu cho từng chỉ số và dùng các lô khác của cùng class có đủ mẫu để đối chiếu. Nếu mẫu hoặc đối chiếu chưa đủ, ghi rõ giới hạn của phép đo và xác minh bằng bằng chứng phù hợp trước khi chốt mã `L-*`.

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị `z − h/2` và trung vị `(z − h/2) − ctx.ground_z(box)` | Từng class | Mốc VF trong README, mặt đất quanh box và trung vị các lô khác | H1 |
| Trung vị dài, rộng, cao và tỉ lệ ngoài khoảng kích thước | Từng class | Bảng 4.3 và cùng class ở các lô khác | H2 |
| Độ lệch theo từng trục từ tâm box đến trung vị tọa độ điểm bên trong (`ctx.points_in`) | Từng class | Cụm điểm LiDAR, view bên và cùng class ở các lô khác | H3 |
| Tỉ lệ cặp Cyclist–Car chênh yaw trên 135° (`ctx.neighbors`) | Cyclist | Các lô khác và hướng đầu–đuôi trên ảnh camera | H4 |
| Số và tỉ lệ cảnh báo theo từng mã E | Từng class | Số box cùng class trong lô, đối chiếu theo class giữa các lô | Dùng để chọn box cần soi. Ghi rõ các mã cần đánh giá bằng CVAT. |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 0 | 6 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 1 | 7 |
| lo6 | 0 | 4 | 2 | 1 | 7 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

Tạm tính 0 ở T1 vì frame đối chiếu dự kiến lấy từ Day 24. Kiểm lại `audit_log.csv` trước khi chốt kế hoạch. Nếu đã mở box của sáu lô Day 25 ở T1, trừ vào dự phòng trước, sau đó giảm lượt Vòng 2 chưa dùng nếu cần. Phân bổ ban đầu bốn lượt dự phòng cho bốn lô có nhiều box nhất (`lo1`, `lo3`, `lo5`, `lo6`). Khi đọc cảnh báo T3, ưu tiên lô cần thêm bằng chứng và giữ đủ lượt xác minh cho lô đã sửa. Ghi điều chuyển ở mục 5 nếu kế hoạch đã khóa.

- **Vòng 1** đọc `batch_report.json` và `flags.csv` nếu có. Ghi class, cỡ mẫu, số đo và lý do chọn box. Giang nhận `lo5`, `lo6`.
- **Vòng 2** mở một box có dấu hiệu rõ nhất. Khi nghi có lỗi cả lô, mở thêm tối đa 3 box để xác nhận. Ưu tiên các frame khác nhau và chừa một lượt đối chiếu nếu có thể. Với lô chưa có cảnh báo, lấy 2 box ngẫu nhiên từ hai frame nếu có. Dùng seed dạng `T12-audit-lo1` đến `T12-audit-lo6`. Giang nhận `lo3`, `lo4`.
- **Vòng 3** dùng ít nhất 2 box khác với nhóm box đã dùng để đo tham số sửa, nếu lô có sửa. Giang xác minh `lo1`, `lo2`.
- Ghi một dòng `opened=Y` và mã `reviewer` cho mỗi lượt mở hoặc mở lại. Đếm toàn nhóm bằng `python scripts/audit_report.py ket-qua/audit_log.csv`. Lượt QC ở T6 được ghi riêng trong `qc.csv`.

## 4. Khi nào dừng, khi nào kết luận

- Cảnh báo của script là căn cứ chọn mẫu. Kết luận lỗi cả lô khi số đo và view trong CVAT cho thấy cùng một dạng lệch lặp ở nhiều box cùng class và lệch rõ so với các lô đối chiếu. Ghi kèm `frame`, `box_id`, cỡ mẫu và số đo.
- Ghi `L-NONE` khi số đo của các class đủ mẫu nằm trong khoảng nhóm chấp nhận và kiểm tra ngẫu nhiên cho kết quả phù hợp. Nếu chỉ thấy lỗi lẻ, đưa ví dụ vào phiếu lỗi model. Với bằng chứng mơ hồ hoặc mẫu quá nhỏ để quyết định, ghi `Hold` và nêu dữ liệu còn thiếu.
- Sửa theo tham số đo được, ghi phạm vi và chỉ số trước/sau vào `fix_log.csv`. Giữ bản sửa khi chỉ số cải thiện và còn khớp với point cloud hoặc ảnh ở ít nhất 2 box khác. Nếu chỉ số xấu đi, hoàn tác bản thử rồi xét lại lô.
- Dừng mở thêm khi đã đủ căn cứ cho quyết định hoặc đạt trần 40 lượt, đồng thời ghi lại điểm còn bất định.

## 5. Thay đổi/điều chỉnh tiêu chí (ghi giờ và lý do)

### Rà soát hồ sơ trước khi khóa · 12/12/2026

- **Không ghi lùi giờ hoặc xác nhận đã push trước hạn từ timestamp commit.** Git lưu commit `35602f4` lúc 12:29:18 ngày 11/12/2026, nhưng mốc này không chứng minh thời điểm push lên GitHub. Nhờ Coach xác nhận lịch sử push nếu tiêu chí chấm yêu cầu.
- Khi đối chiếu `src/batch_checks.py` với H1–H4 đã đăng ký, phát hiện code dùng một số ngưỡng khác và chưa so sánh liên lô (chi tiết ở `plan.md`, mục 4 và `script_note.md`). **Chưa đổi ngưỡng trong lần rà soát này** vì cần thống nhất với P3 và tránh điều chỉnh hồi cứu để giữ bốn kết quả đã biết. Tới trước khóa, nhóm phải chọn: khôi phục đúng phép kiểm đã đăng ký rồi chạy lại; hoặc ghi nhận thay đổi tiêu chí có thời điểm/lý do và đánh giá lại sáu lô. Các con số hiện tại chỉ là kết quả theo code đã nhận.
- **Cập nhật code trước khóa · 12/12/2026 09:41 ICT (02:41 UTC), theo yêu cầu rà rubric:** `batch_checks.py` đã bổ sung mốc trung vị liên lô, để lại evidence cả khi `L-NONE`, và áp guard nhất quán cho H1/H2/H3 để tránh cảnh báo nhầm đã biết (`lo5` Pedestrian, `lo2` Cyclist/Car). H4 giữ chỉ số đăng ký và ghi rõ chỉ số phụ 12 m/cùng phía; `lo3` chỉ bị gắn cờ theo chỉ số phụ (`8/9`), vì H4 đăng ký mới đạt `7/17=41.2%`, chưa đủ `60%` và chênh peer `18.3 pp`, dưới ngưỡng `25 pp`. Guard và chỉ số phụ là thay đổi sau kế hoạch gốc; code evidence phân biệt rõ chúng để Coach có thể chấm và nhóm không khẳng định đã đạt H4 đăng ký. Chạy lại sáu lô cho kết quả bốn ứng viên (`lo1`, `lo3`, `lo4`, `lo6`), không gắn cờ `lo2`/`lo5`; bản sau sửa không còn cờ batch. Vẫn cần đối chiếu đáp án Coach và xác nhận trên CVAT trước khi chốt.
- Bản nộp hiện là nộp tạm trên nhánh `2A202603056`; chưa tạo tag khóa. Sau phản biện, mọi thay đổi phán quyết phải theo `verdict_revised.json` và nêu số liệu giải thích.
