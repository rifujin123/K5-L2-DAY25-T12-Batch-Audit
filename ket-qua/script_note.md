# Ghi chú script · Nhóm T12

_(Phụ trách script: `P1` · Nguyễn Viết Quang. Rà theo rubric ngày 12/12/2026.)_

## Phạm vi và nguyên tắc

`src/batch_checks.py` đo box trong bán kính ngang 50 m. Bốn rule batch so từng class của lô với các lô khác có đủ mẫu, bỏ chính lô đang xét khỏi mốc tham chiếu. Báo cáo giữ evidence cả khi `L-NONE`, để thấy số đo, số box, mốc tham chiếu và điều kiện nào chưa đủ.

Các điều kiện bổ sung dưới đây là guard chống cảnh báo nhầm đã thấy trên dữ liệu này. Chúng được ghi rõ để Coach có thể đối chiếu; kết quả theo code không tự thay cho kiểm tra ảnh/point cloud hoặc đáp án Coach.

## Bốn rule batch

1. **`L-Z` / H1:** theo class, cần `n >= 10`, `|median_dz| > 0.30 m`, chênh ít nhất `0.20 m` so với trung vị `median_dz` của tối thiểu hai lô đối chiếu đủ mẫu. Thêm guard: ít nhất `70%` box phải lệch cùng chiều quá `0.25 m`. Trước sửa, `lo6` Car có `median_dz=+0.518 m`, peer median `+0.079 m`, chênh `+0.439 m`, consistency `0.795`; Cyclist lần lượt `+0.555`, `+0.116`, `+0.439 m`, consistency `0.750`. `lo5` Pedestrian có median `+0.494 m`, nhưng consistency `0.600`, nên không kích hoạt cả lô; cần kiểm mặt đỡ bằng view cạnh.
2. **`L-SIZE` / H2:** theo class, cần `n >= 10`, hơn `35%` box có ít nhất một cạnh ngoài Bảng 4.3 và cao hơn peer median ít nhất `20` điểm phần trăm. Guard xác nhận ít nhất `70%` các box ngoài bảng có cùng chữ ký cạnh/phía lệch. Trước sửa, `lo4` Car: `135/135` ngoài bảng, peer median `42.6%`, chênh `57.4` điểm phần trăm; chữ ký trội là `l-,w-,h-` với mức `75.6%`. `lo2` Cyclist có `14/30` ngoài bảng nhưng chữ ký trội chỉ `57.1%`, nên là tín hiệu cần xem chứ không gắn cờ batch.
3. **`L-XY` / H3:** theo class, cần `n >= 10` box có ít nhất 5 điểm, độ lớn vector median offset `>0.30 m`, cao hơn peer median ít nhất `0.15 m`, và tối thiểu hai lô đối chiếu đủ mẫu. `lo1` Cyclist: `0.321 m`, peer median `0.019 m`, chênh `0.302 m`; được gắn cờ. `lo2` Car đạt `0.555 m`, peer median `0.157 m`, nhưng Car-only shift được giữ thành `candidate` cần xem view trên/bên, không kết luận `L-XY` vì LiDAR tự che khuất có thể dồn điểm về phía gần. Khi một class khác cũng corroborate thì mới phát cờ batch.
4. **`L-YAW` / H4:** chỉ số đăng ký ghép mỗi Cyclist với Car gần nhất trong `8 m`; cần `n >= 8`, tỷ lệ chênh yaw `>135°` ít nhất `60%` và cao hơn peer median ít nhất `25` điểm phần trăm. `lo3` đạt `7/17 = 41.2%`, hơn peer median `22.9%` chỉ `18.3` điểm, nên **không đạt H4 đăng ký**. Vì H4 này bỏ sót mẫu ngược hướng thấy rõ, code còn giữ chỉ số phụ đã dùng trong lần rà soát: cặp song song cùng phía trong `12 m`, ngược hướng `>150°`, ít nhất 8 cặp và tỷ lệ `>=70%`. `lo3` đạt `8/9 = 88.9%`, nên được đưa ra xem xét `L-YAW`; evidence ghi rõ cờ chỉ đến từ rule phụ và cần xác nhận đầu–đuôi trên camera. Đây là sai khác so với giả thuyết ban đầu, đã ghi vào change log; không coi nó là đạt H4 đăng ký.

## Kết quả tái lập trên sáu lô

| Lô | Trước sửa: cờ batch | Sau sửa: cờ batch | Bằng chứng chính |
| --- | --- | --- | --- |
| lo1 | `L-XY` | `L-NONE` | Cyclist offset `0.321 → 0.024 m` |
| lo2 | `L-NONE` | `L-NONE` | Car-only XY là candidate xem tay; class nhỏ/ngoại lệ kích thước không qua guard |
| lo3 | `L-YAW` (rule phụ) | `L-NONE` | Cặp phụ ngược `8/9 → 1/9`; H4 đăng ký trước sửa chỉ `41.2%` |
| lo4 | `L-SIZE` | `L-NONE` | Car ngoài bảng `135/135 → 48/135`; E3 `48 → 1` |
| lo5 | `L-NONE` | `L-NONE` | Pedestrian có median cao nhưng phân tán, consistency `0.600` |
| lo6 | `L-Z` | `L-NONE` | Car median dz `+0.518 → +0.068 m`; peer evidence được lưu |

Lệnh tái lập đã chạy:

```sh
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json --flags ket-qua/flags_sau_sua.csv
```

Kết quả hiện tại: `516 → 395` dòng cờ box (E2/E3/E6); bốn cảnh báo batch trước sửa và không cảnh báo batch sau sửa. Dòng cờ không phải số box lỗi duy nhất, cũng không phải nhãn đúng/sai. Các file JSON lưu evidence theo class kể cả với `L-NONE`.

## Cảnh báo nhầm và giới hạn

- Guard consistency ở H1 tránh gọi `lo5` Pedestrian là lỗi cao độ cả lô chỉ từ median `+0.494 m`; view cạnh còn cần phân biệt vỉa hè/bậc cao với lỗi Z.
- Guard cùng chữ ký ở H2 loại tín hiệu rải rác của Cyclist `lo2`; Car `lo4` có lệch cùng phía trên cả ba cạnh.
- Car-only XY ở `lo2` chỉ là candidate vì điểm LiDAR có thể lệch tâm do tự che khuất; không tự dịch toàn bộ box theo median điểm.
- E2/E3/E6 là rule trên box hiện có. Script không xác nhận vật thật, không tìm box bị thiếu (E5), không tự chấm class (E4), occlusion (E8), hay đầu xe Cyclist từ LiDAR. E6 ít điểm chỉ là dấu hiệu xem xét, không phải lệnh xóa.
- Bộ này cho thấy rule bốn lô theo dữ liệu đang có, chưa chứng minh mức chính xác trên đáp án ẩn/Coach. Khi có đáp án, so từng true/false positive/negative và cập nhật các ngưỡng có change log, không chỉnh chỉ để giữ bốn kết quả.
