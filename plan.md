# Plan chi tiết của Quang (P1) sau khi rà GitHub

Khởi tạo từ lần kiểm tra GitHub ngày **11/12/2026**; trạng thái mới nhất sau rà rubric ngày **12/12/2026** là nhánh `2A202603056` đã push commit `651dfc9` làm bản nộp tạm. `main` trên origin vẫn ở `90da817`. Các mục bên dưới là kế hoạch nhận bàn giao ban đầu; xem **mục 10 “Cập nhật theo rubric”** để biết việc nào đã hoàn tất và thứ tự ưu tiên hiện tại. Kế hoạch kiểm định gốc của nhóm vẫn ở `ket-qua/audit_plan.md`.

## 1. Giang đã làm gì? Phần của Quang hiện là gì?

**Giang đã đưa lên cả đầu ra P1, P2, P3, không chỉ riêng P3.** Lịch sử Git cho thấy:

| Commit | Tác giả | Nội dung |
| --- | --- | --- |
| [`84a4d68`](https://github.com/rifujin123/K5-L2-DAY25-T12-Batch-Audit/commit/84a4d68701ada6d7d392b7d717ed3e5c09b5139b) | Giang (`Derr`) | Thêm `audit_plan.md`, `lo3_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`. |
| [`35602f4`](https://github.com/rifujin123/K5-L2-DAY25-T12-Batch-Audit/commit/35602f4b4ef7dea41dc90afddb874600b220de6f) | Giang (`Derr`) | Hoàn thiện `batch_checks.py`, báo cáo trước/sau, ghi chú script, nhật ký, QC, quyết định, phiếu lỗi, `lo1_fixed.json`, báo cáo nhóm. |
| `0368785` | Giang | Merge nhánh `2A202603073` vào `main`. |
| `90da817` | Quang | Cập nhật `TEAM.md`, khai tên và MSSV. |

Nhánh `origin/2A202603073` đã nằm trong lịch sử `main`. Đối chiếu remote hiện có hai nhánh này và **chưa có tag `lock-d25`, `submit-d25`**.

Theo [TEAM.md](TEAM.md), Quang vẫn chịu trách nhiệm **P1 — script và số liệu kiểm định**:

| Phạm vi | Việc Quang chịu trách nhiệm |
| --- | --- |
| Máy/task | Giữ CVAT `lo1`, `lo2`; máy Quang giữ đủ sáu lô để chạy script. |
| Script | Đọc, giải thích, hoàn thiện `src/batch_checks.py`; chạy báo cáo trước/sau; hoàn tất `script_note.md`. |
| T4 vòng 1 | Đọc báo cáo `lo1`, `lo2`. |
| T4 vòng 2 | Kiểm tra/sửa `lo5`, `lo6`. |
| T4 vòng 3 | Xác minh bản sau sửa `lo3`, `lo4`. |
| QC | Chấm `lo1`, `lo2`, theo `decision.md` hiện tại. |
| Hồ sơ | Bàn giao số liệu cho Khôi/P2, Giang/P3; viết báo cáo cá nhân và nội dung slide về script. |

**Việc tiếp theo là nhận bàn giao, kiểm chứng, xử lý điểm chưa khớp và hoàn tất phần cá nhân.** Không cần viết lại từ starter. Khi báo cáo, phân biệt phần Giang đã chuẩn bị với phần Quang thực sự chạy lại, sửa hoặc trực tiếp kiểm tra. Tên `reviewer=P1` trong CSV chưa đủ để xác nhận Quang đã mở box đó.

## 2. Hiện trạng đã kiểm chứng tại máy

| Hạng mục | Kết quả kiểm tra | Việc còn lại |
| --- | --- | --- |
| Dữ liệu | Đủ sáu lô, 36 frame, 1.092 box trước lọc bán kính, đủ 36 BIN tương ứng. | Giữ dữ liệu gốc để đối chiếu. |
| Script | Có bốn `batch_rule_base/size/xy/yaw`, ba `rule_base/size/points`. | Xử lý khác biệt với audit plan ở mục 4. |
| Báo cáo gốc | Chạy lại khớp nội dung JSON đang commit và khớp các dòng `flags.csv`: 516 cờ, bốn cảnh báo cấp lô. | Hiểu nguồn của từng số đo. |
| Báo cáo sau sửa | Chạy lại khớp JSON đang commit: không còn cảnh báo cấp lô, còn 395 cờ từng box. | Giải thích cờ còn lại và giới hạn kết luận. |
| Bốn JSON fixed | Khớp phép biến đổi trong log, giữ frame/số box: `lo1` 220 box, `lo3` 38 Cyclist, `lo4` 135 Car, `lo6` 192 box; đã import vào task CVAT 8–11, khớp JSON theo frame/hình học. | Xác minh box khớp vật thật và xử lý box dư/nghi vấn; import đúng không chứng minh chất lượng. |
| Nhật ký T4 | 36/40 lượt; mỗi lô 6, mỗi vai 12; còn 4 theo CSV hiện tại. | Xác nhận các lượt P1 có quan sát/bằng chứng thật. |
| QC | 60 dòng hợp lệ về ID/class/hash file cuối, khớp mẫu seed `T12`; từng lô `12/11/9/11/9/8`. | Xác nhận việc chấm trực tiếp, nhất là 23 dòng P1 ở `lo1`–`lo2`. |
| Checkpoint | `plan`, `script`, `audit`, `lock` qua sau khi sửa validator; `submit` còn thiếu báo cáo cá nhân P2/P3. | Hoàn tất xác nhận nội dung và thực hiện các mốc khóa/nộp theo hướng dẫn nhóm. |
| Hồ sơ nộp tạm | Đã có báo cáo nhóm, báo cáo Quang, PDF 5 trang và commit trên nhánh `2A202603056`; chưa có tag khóa/nộp. | Cần báo cáo P2/P3, xác nhận QC/chất vấn và xử lý các điểm rubric còn thiếu. |

Bản chạy lại lưu ở `local/quang-review/`, được Git bỏ qua, không ghi đè kết quả nhóm. Bản plan cũ giữ tại `local/quang-review/plan-truoc-ra-soat.md`.

### Kết quả sáu lô hiện có

| Lô | Trước sửa theo script hiện tại | Bản cuối/phép sửa | Số liệu cần giải thích |
| --- | --- | --- | --- |
| `lo1` | `L-XY` | `lo1_fixed.json`, toàn lô `dx=-0.40`, `dy=+0.35`. | Cyclist `|xy|=0.321 → 0.020 m`; P2 sửa, P3 xác minh theo log. |
| `lo2` | `L-NONE` | Giữ `data/lo2/prelabel.json`. | Không có cảnh báo cấp lô; vẫn có thể có lỗi box và class ít mẫu. |
| `lo3` | `L-YAW` | `lo3_fixed.json`, Cyclist `dyaw=3.14159`. | Cặp song song cùng phía ngược trên 150°: `8/9 → 1/9`; P3 sửa, P1 xác minh theo log. |
| `lo4` | `L-SIZE` | `lo4_fixed.json`, Car scale ba chiều `1.1765`, giữ đáy. | Car trong Bảng 4.3 `0/135 → 87/135`; E3 trên Car `48 → 1`. |
| `lo5` | `L-NONE` | Giữ `data/lo5/prelabel.json`. | Pedestrian có độ lệch ground phân tán; E6 lẻ ghi `TK-4`. Không có file fixed. |
| `lo6` | `L-Z` | `lo6_fixed.json`, toàn lô `dz=-0.45 m`. | Car `med_dz=+0.518 → +0.068 m`; Cyclist `+0.555 → +0.105 m`. |

Các file fixed nằm trong `ket-qua/`. Đây là kết quả tái lập từ code/hồ sơ hiện tại, **chưa phải đối chiếu với đáp án Coach**. Câu “đúng 4/4” trong ghi chú hiện có chưa được xác nhận bằng nhãn chuẩn trong lần rà soát này.

## 3. Bước 1 — hiểu code và tái lập kết quả

**Ưu tiên đầu tiên, dự kiến 15–20 phút cho việc nhận bàn giao.**

- [ ] Đọc `TEAM.md`, `ket-qua/audit_plan.md`, `src/batch_checks.py`, `ket-qua/script_note.md`, hai báo cáo JSON và `fix_log.csv`.
- [ ] Theo luồng `find_lots → read_lot → LotContext → rule_* / batch_rule_* → run → main` để biết nguồn của từng số.
- [ ] Nắm ba chi tiết: chỉ đo box trong bán kính ngang 50 m; `box_id=p<n>` là thứ tự box trong đúng frame JSON; `--fixed ket-qua` dùng fixed nếu có, còn `lo2`, `lo5` dùng gốc.
- [ ] Phân biệt mã `L-*` trong báo cáo cấp lô với E2/E3/E6 trong CSV. Các E-code khác cần bằng chứng/công cụ bổ sung.

Các lệnh dưới đã chạy thành công khi rà soát. Nếu cần tái lập, chạy ở thư mục repo:

```sh
mkdir -p local/quang-review
python src/batch_checks.py data --out local/quang-review/batch_report.json --flags local/quang-review/flags.csv
python src/batch_checks.py data --fixed ket-qua --out local/quang-review/batch_report_sau_sua.json --flags local/quang-review/flags_sau_sua.csv
python scripts/audit_report.py ket-qua/audit_log.csv
python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua
python -m labkit --checkpoint script
python -m labkit --checkpoint audit
```

Chỉ chạy tiếp khi lệnh trước thành công. Nếu chưa thay code/JSON, kết quả phải khớp mốc mục 2; nếu khác thì kiểm tra đầu vào và phiên bản code trước.

**Xong bước này khi:** Quang giải thích được vì sao mỗi lô có/không có cờ và nguồn số liệu trong báo cáo. Phần chạy lại bằng máy đã thực hiện trong lần rà soát; phần đọc hiểu do Quang tiếp nhận.

## 4. Bước 2 — xử lý code khác audit plan

**Ưu tiên cao nhất trong phần kỹ thuật.** Bốn giả thuyết đã push ban đầu khác tiêu chí code Giang viết. Theo rubric, đã sửa `src/batch_checks.py` để so liên lô và xuất evidence cho mọi lô. Quy tắc hiện hành và giới hạn được ghi ở `ket-qua/script_note.md`:

| Quy tắc | Kế hoạch gốc `audit_plan.md` | Code trong commit `35602f4` trước khi Quang sửa |
| --- | --- | --- |
| H1 / `L-Z` | `n≥10`, `|median dz|>0.30 m`, cách trung vị cùng class ở các lô đối chiếu ít nhất `0.20 m`. | `n≥10`, `|median dz|>0.30 m`, ≥70% box lệch cùng chiều hơn `0.25 m`; thiếu so liên lô. |
| H2 / `L-SIZE` | `n≥10`, trên 35% ngoài Bảng 4.3, cao hơn trung vị đối chiếu ít nhất 20 điểm phần trăm. | Trên 80% ngoài bảng và trên 30% có E3; thiếu so liên lô. |
| H3 / `L-XY` | Từng class đủ mẫu, ≥5 điểm/box, `n≥10`, `|median vector|>0.30 m`, cao hơn đối chiếu ít nhất `0.15 m`. | Chỉ Cyclist kích hoạt với `>0.25 m`; Car/Pedestrian chỉ có thống kê; thiếu so liên lô. |
| H4 / `L-YAW` | Car gần nhất trong 8 m, ≥8 cặp, ≥60% lệch trên 135°, cao hơn đối chiếu ít nhất 25 điểm phần trăm. | Kích hoạt bằng cặp trong 12 m, cùng phía, chỉ lấy cặp gần song song/ngược; ≥70% lệch trên 150°. Số đo 8 m không quyết định cờ. |

Ở commit `35602f4`, `run()` xử lý từng lô độc lập, chưa tổng hợp mốc cùng class từ các lô còn lại; mục 5 trong audit plan còn trống.

**Cập nhật sau yêu cầu sửa code:** điểm này đã xử lý trong `src/batch_checks.py` trên nhánh hiện tại. H1–H3 nay so với peer median và giữ evidence mọi lô; các guard chống cảnh báo nhầm và H4 phụ được mô tả tại `ket-qua/script_note.md` và change log ở `ket-qua/audit_plan.md`.

Các thay đổi code đã thực hiện sau khi nhận ảnh rubric:

1. [x] Tính metrics đủ sáu lô và so với các lô cùng class, bỏ lô đang xét khỏi peer median.
2. [x] Xuất n, median, chênh peer và điều kiện cờ kể cả `L-NONE`; ghi riêng cờ đăng ký và tín hiệu phụ H4.
3. [x] Thêm guard đã nêu lý do: H1 consistency để tránh Pedestrian lo5; H2 chữ ký cạnh để phân biệt scale cả lô với outlier rải rác; H3 không kết luận từ Car-only centroid bias.
4. [x] Ghi thay đổi và giờ/lý do vào mục 5 của `ket-qua/audit_plan.md`, giữ nguyên giả thuyết gốc.
5. [x] Chạy lại sáu lô: trước sửa 516 cờ box và bốn lô có tín hiệu; sau sửa 395 cờ box và không lô nào có cờ batch. `lo2` và `lo5` không bị gắn cờ nhầm trên data này.
6. [ ] Đối chiếu true/false positive với đáp án Coach, kiểm thủ công từng box nghi vấn và xác nhận bằng camera/side-view. Kết quả hiện tại chưa là xác nhận ground truth.
7. [ ] Nếu Coach đưa bằng chứng ngược, cập nhật ngưỡng/quyết định, log lại thay đổi, chạy lại đầu/cuối; không sửa nhãn chỉ để ép kết quả khớp.

**Trạng thái:** code và ghi chú hiện thống nhất; dữ liệu tái lập được. Bước chỉ hoàn tất khi Coach xác nhận các mã cảnh báo và người kiểm xác nhận box trên CVAT.

## 5. Bước 3 — nhận bàn giao và xác minh phần T4 của Quang

**Dự kiến 20–30 phút nếu đã có bằng chứng mở box; lâu hơn nếu còn lượt chưa thực hiện.**

### Trạng thái import và kiểm tra nhãn trên CVAT

CVAT local phiên bản `2.83.0`. Đã tạo các task review mới `D25-T12-FINAL-lo1/lo3/lo4/lo6` (task 8–11) và chạy `local/quang-review/check_cvat_import.py`. Tại thời điểm tạo báo cáo, cả bốn task khớp JSON về frame và hình học: `220/220`, `183/183`, `170/170`, `192/192`; thiếu/dư/khác hình học đều 0.

Đây chỉ xác nhận import đúng file fixed. Quan sát camera sau đó cho thấy còn box thừa/nghi vấn; người dùng đã sửa một phần và nhận xét còn khá nhiều box dư. Không có báo cáo kiểm lại CVAT sau lần sửa gần nhất trong repo này, nên trạng thái live hiện tại cần chạy lại check và kiểm chất lượng vật thật. Không chạy lệnh create lên task đã có annotation vì script không ghi đè.

Đã chuẩn bị `local/quang-review/cvat-final/`: bản sao đúng bốn file fixed, đặt tên `prelabel.json` theo giao diện lệnh `create`, kèm liên kết tới ZIP gốc của từng lô. Bản sao đã được đối chiếu với file fixed; bộ nhập chứa đầy đủ nhãn mỗi lô, không chỉ các box bị sửa.

Lệnh dưới chỉ dùng để tạo task review mới nếu cần nạp lại bản mới; thay `TAI_KHOAN_CVAT` bằng tên đăng nhập thật:

```sh
python scripts/prelabel.py create --data local/quang-review/cvat-final --group T12-FINAL --lot 1 --lot 3 --lot 4 --lot 6 --host http://localhost:8080 --user TAI_KHOAN_CVAT
```

Script hỏi mật khẩu trong terminal, tạo task mới với dữ liệu và nhãn cuối. `T12-FINAL` chỉ đặt tên task review; mã nhóm và seed QC vẫn là `T12`. Dùng task gốc cho `lo2`, `lo5` vì không có bản fixed. Không chạy `create` mặc định với dữ liệu gốc rồi coi đó là bản fixed.

Nếu task cùng tên đã có annotation, `create` giữ nguyên và không cập nhật nhãn. Nếu cần nhập phiên bản khác, chuẩn bị đúng bộ đầu vào và dùng tiền tố task mới. Sau khi upload thành công, mở task mới để kiểm; bản gốc vẫn dùng để đối chiếu các lượt trước sửa.

### Vòng 1: đọc `lo1`, `lo2`

- [ ] `lo1`: đọc `L-XY`, số Cyclist đủ điểm, `med_dx/med_dy`, độ lớn vector và các lô đối chiếu. Giải thích vì sao phép dịch `(-0.40,+0.35)` khác vector thống kê `(-0.213,+0.240)`; cần dẫn phương pháp chọn tham số và cải thiện thực đo.
- [ ] `lo2`: giải thích `L-NONE` theo từng phép kiểm; nêu Truck/Bus ít mẫu sau lọc 50 m. Không suy ra mọi box đều đúng.
- [ ] Đọc báo cáo không tốn lượt; mở CVAT ngoài QC thì ghi thêm lượt thực tế.

### Vòng 2: `lo5`, `lo6`

CSV hiện gán P1 tám lượt sau; đối chiếu đúng task/frame/class và bản JSON:

| Lô | Frame/box trong log P1 | Nội dung cần xác nhận |
| --- | --- | --- |
| `lo5` | `s02f33/p18`, `s05f19/p7`, `s01f18/p21` — Pedestrian | Chênh ground có do địa hình/vỉa hè không; box có ôm người thật không; đủ căn cứ loại `L-Z` hay còn chưa kiểm. |
| `lo5` | `s02f33/p2` — Car | Kiểm chứng E6 lẻ trong `TK-4`; một điểm LiDAR và score thấp chỉ là dấu hiệu, cần xem cảnh/camera trước khi gọi box ma. |
| `lo6` | `s02f34/p24`, `s03f57/p39`, `s01f43/p2` — Car; `s05f41/p3` — Cyclist | Sai lệch Z có lặp ở các frame/class; tham số `dz=-0.45 m` có căn cứ; kiểm đúng bản gốc/fixed của lượt đó. |

- [ ] Xác nhận lượt nào Quang đã làm, lượt nào là ghi chép nhận bàn giao. Dòng sai người hoặc mô tả việc chưa diễn ra phải đính chính theo thực tế và ghi lý do.
- [ ] `lo5`: giữ gốc nếu chỉ có lỗi lẻ; ghi giới hạn nếu chưa phân biệt được địa hình với lỗi Z.
- [ ] `lo6`: phép hạ toàn lô không được đổi x/y, kích thước, yaw hoặc số box. Đối chiếu JSON đã xác nhận phép biến đổi đúng; chất lượng còn cần quan sát trực tiếp.
- [ ] Không cần tạo lại `lo6_fixed.json`. Nếu thử lại phép sửa thì xuất vào `local/quang-review/` rồi so, tránh ghi đè bản nhóm.

Hai lượt xác minh độc lập sau sửa `lo6` đang gán P2 tại `s01f56/p3`, `s04f47/p1`; Quang đối chiếu kết quả với Khôi.

### Vòng 3: `lo3`, `lo4`

| Lô | Frame/box đang gán P1 | Điều kiện xác nhận |
| --- | --- | --- |
| `lo3` | `s05f12/p4`, `s05f24/p26` — Cyclist | Xem bản fixed, xác định đầu–đuôi bằng camera; không chỉ so yaw với Car. Khác mẫu P3 chọn phép sửa. |
| `lo4` | `s02f27/p3`, `s04f07/p1` — Car | Xem bản fixed; box bao vật hợp lý, không phình sang vật kế bên; giữ đáy đúng sau scale. Khác mẫu chọn tham số. |

- [ ] Xác nhận bốn lượt có quan sát thật và dùng đúng JSON cuối.
- [ ] Nếu cần xem fixed trong CVAT, làm tại máy giữ lô. Task phải chứa đúng nhãn cuối; nếu cần import thì dùng task trống riêng cùng dữ liệu, không đẩy chồng task gốc có annotation. Lượt T4 mở thêm vẫn ghi ngân sách.
- [ ] Báo Giang nếu sửa chưa hiệu quả hoặc thiếu camera xác nhận hướng. So JSON không đủ để ghi “đã xác minh trên CVAT”.

### Ngân sách còn lại

Theo CSV hiện tại đã dùng **36/40**, còn **4**. Rà bằng chứng có sẵn trước khi mở thêm; không mở lại cả 12 lượt P1 mà vẫn giữ tổng 36. Mở lại T4 cũng tính phí. Nếu cần đính chính nhật ký, Khôi tính lại từ lượt thực tế, giữ lý do đính chính; không xóa lượt đã mở để giảm tổng.

Đề hướng dẫn **mở một box rồi mở thêm tối đa ba box** để xác nhận nghi lỗi cả lô, tức tối đa bốn box ở bước đó. Plan cũ diễn đạt chưa đúng điểm này.

**Xong bước này khi:** dòng P1 được xác thực, log truy được phép sửa/mẫu kiểm lại, ngân sách thực tế không vượt 40; chỗ thiếu chứng cứ được báo rõ để Giang cân nhắc.

## 6. Bước 4 — QC của Quang và cờ còn lại

**Dự kiến 20–30 phút nếu 23 box QC chưa được Quang chấm trực tiếp.**

Danh sách từng box, `pp_id`, tọa độ và cách xem được lưu trong [checklist CVAT tại máy](local/quang-review/kiem-tra-cvat.md). `lo2` không có `pp_id` trong JSON nên cần đối chiếu frame, class và hình học thay vì đoán ID trong CVAT.

- [ ] Kiểm 12 dòng `lo1`, 11 dòng `lo2` đang gán `reviewer=P1`, trên `lo1_fixed.json` và gốc `lo2`.
- [ ] Xác nhận `code/level/note` theo quan sát thật. Các dòng P1 có cả OK, năm E2 mức nhẹ và một E3 mức nhẹ; bảng summary chỉ hiện số lỗi chính/nặng nên số 0 không có nghĩa tất cả box đều OK. Hợp lệ về hash/ID không chứng minh đã xem chất lượng.
- [ ] Giữ mẫu seed `T12`, không đổi mẫu để bỏ box khó. Nếu hình học file cuối đổi, hash và lượt chấm cũ cần rà lại.
- [ ] QC T6 là lượt riêng, không cộng vào 40 lượt T4; ghi đúng loại hoạt động thực tế.
- [ ] Gửi Giang kết quả hai lô, ví dụ nghi vấn và đề xuất có số. P3 chốt quyết định chung.

| Loại cờ | Trước sửa | Sau sửa |
| --- | ---: | ---: |
| E2 | 400 | 346 |
| E3 | 66 | 19 |
| E6 | 50 | 30 |
| **Tổng dòng cờ** | **516** | **395** |

Một box có thể mang nhiều cờ: đây không phải số box lỗi duy nhất, cũng chưa phải số lỗi thật. Không còn cờ cấp lô chỉ nghĩa là các rule cấp lô hiện tại không kích hoạt. Khi giải thích Release, kết hợp số đo, đối chiếu liên lô, quan sát và QC; không đồng nhất các E-code còn lại với lỗi cả lô.

**Xong bước này khi:** 23 dòng QC P1 phản ánh việc chấm thật; ghi chú giải thích được cảnh báo nhầm/điểm bỏ sót. Nếu code mới đổi kết luận thì rà lại `decision.md`/`diagnosis.json` cùng Giang trước khóa.

## 7. Bước 5 — gỡ lỗi hồ sơ đang chặn lock/submit

### Validator MSSV đã được sửa trong nhánh nộp tạm

- `TEAM.md` hiện có MSSV Quang, Khôi và Giang (`2A202603056`, `2A202603024`, `2A202603073`). MSSV Giang được điền theo nhánh/commit Git có mã sinh viên; đã ghi rõ nguồn đối chiếu.
- `labkit/git_gate.py` trước đây chỉ nhận chữ số; nhánh nộp tạm đã cho phép MSSV chữ-số, đồng thời giữ kiểm tra trùng, thiếu và đường dẫn.
- Đã thêm kiểm thử hồi quy, chạy cùng các kiểm tra liên quan: 18 test pass. `lock` qua; `submit` vẫn chặn do thiếu báo cáo P2/P3, không phải lỗi MSSV.

Việc cần làm trước khi tạo tag:

1. [x] Giang xác nhận/điền MSSV trong `TEAM.md` theo bằng chứng branch/commit; ghi nguồn đối chiếu.
2. [x] Quang sửa validator để nhận định dạng MSSV lớp có chữ và số.
3. [x] Đồng bộ `team_members()`, `MEMBER_REPORT` và `FINAL_ADDITIONS`, vẫn giữ kiểm tra trùng và bảo vệ đường dẫn.
4. [x] Thêm kiểm thử hồi quy và chạy bộ kiểm tra liên quan: 18 test pass; checkpoint `lock` qua. `submit` còn chặn do thiếu báo cáo P2/P3.

### Các mục thiếu đã thấy trực tiếp

- [x] Báo cáo Quang: `report/team/2A202603056_NguyenVietQuang.md` đã có bản nộp tạm.
- [ ] Báo cáo cá nhân Khôi/Giang do từng người hoàn thiện; hiện repo chưa có báo cáo cá nhân nào.
- [x] `ket-qua/present.pdf`, đúng năm slide T8 (đã cập nhật nội dung theo rubric ngày 12/12).
- [ ] `lock-d25`, rồi `submit-d25` do Giang phụ trách.

Checkpoint `submit` hiện chưa qua do thiếu báo cáo cá nhân P2/P3. Không tạo tag khóa/nộp cho bản provisional.

## 8. Bước 6 — báo cáo cá nhân và phần slide

**Dự kiến 20–30 phút.**

### Báo cáo cá nhân của Quang

- [ ] Nêu vai P1, phần nhận từ Giang, phần Quang tự kiểm chứng/điều chỉnh/thực hiện.
- [ ] Điền T1; vòng 1 `lo1/lo2`; vòng 2 `lo5/lo6`; vòng 3 `lo3/lo4`: kết luận, dấu hiệu nhìn thấy, việc còn thiếu.
- [ ] Nêu một cảnh báo nhầm có bằng chứng, chẳng hạn nghi `L-Z` trên Pedestrian `lo5`. Chưa xác minh địa hình thì ghi là nhận định trong hồ sơ cần kiểm lại.
- [ ] Nêu một box Quang định giữ nhưng sau xem phải sửa, từ trải nghiệm thật; không suy ra trải nghiệm cá nhân từ CSV có sẵn.
- [ ] Nêu điểm script chưa làm được: thiếu box, sai class, occlusion, ít điểm/box ma, hoặc so liên lô chưa có.
- [ ] Trả lời ba exit ticket trong `ngay-25/phieu-ca-nhan.md`: phân biệt lỗi lô/box bằng số; bằng chứng giữ/hoàn tác phép sửa và mẫu khác để xác minh; lô chỉ còn bảy box đủ QC thì Hold, ghi `qc_shortfall` trong `diagnosis.json`.
- [ ] Phần tự đối chiếu sau T7 chỉ điền sau khi có đáp án.

### Bàn giao nội dung cho bộ năm slide

| Slide | Quang bàn giao |
| --- | --- |
| 1. Lô hỏng và số liệu | Bảng trước/sau sáu lô, thông số sửa và giới hạn chẩn đoán. |
| 2. Ngân sách | Số lượt từ log cuối; mốc hiện tại 36/40, P1 có 12 lượt T4. |
| 3. Script đúng/nhầm | Một phát hiện, một cảnh báo nhầm đã xác nhận, số trước/sau; điểm khác audit plan và cách xử lý. |
| 4. Quyết định/điều bỏ sót | Một quyết định Quang đổi hoặc còn chưa chắc, bằng chứng cụ thể; bổ sung sau đáp án/phản biện khi có. |
| 5. Bài học | Vì sao phải kiểm số đo với vật thật, không đồng nhất cờ script với lỗi đã xác nhận. |

Slide dùng số liệu, bảng, biểu đồ/sơ đồ được phép; ảnh/point cloud/calib giữ ở máy theo quy định nộp bài.

## 9. Bàn giao và điều kiện hoàn tất

| Người nhận | Quang bàn giao | Điều kiện nhận |
| --- | --- | --- |
| Khôi — P2 | Lượt P1 thực tế/đính chính, bằng chứng `lo5/lo6`, xác minh `lo3/lo4`, ví dụ lỗi lẻ. | Log/phiếu lỗi thống nhất, tổng lượt thực tế được tính lại. |
| Giang — P3 | Báo cáo mới nhất, khác biệt audit plan, thay đổi có giờ/lý do, QC `lo1/lo2`, mục chưa kiểm. | Đủ căn cứ chốt quyết định, không ghi việc chưa làm thành đã làm. |
| Nhóm | Báo cáo cá nhân, số liệu slide P1, bản sửa validator nếu cần. | Đúng tên file/MSSV, qua kiểm tra liên quan. |

Checklist trước khi Quang báo hoàn tất:

- [ ] Giải thích được bốn rule và nguồn số; khác biệt audit plan được xử lý/ghi nhận rõ.
- [ ] Báo cáo trước/sau dùng đúng dữ liệu và code cuối; cờ còn lại có diễn giải.
- [ ] `script_note.md` khớp ngưỡng thực tế, ví dụ nhầm đã kiểm và giới hạn chưa kiểm.
- [ ] T4/QC gán P1 có bằng chứng đúng người/đúng file; ngân sách được đối chiếu.
- [ ] MSSV/validator được xử lý trước khóa; báo cáo cá nhân/slide hoàn tất đúng giai đoạn.
- [ ] Chạy lại `python -m labkit --checkpoint script` và `python -m labkit --checkpoint audit` sau thay đổi liên quan.
- [ ] Giang stage file cuối rồi chạy `lock`, tạo/push `lock-d25` theo `SUBMISSION.md`. Sau khóa chỉ cập nhật hồ sơ T7–T8 được phép; đổi phán quyết dùng `verdict_revised.json`, không sửa diagnosis đã khóa.
- [ ] Đủ báo cáo cá nhân/PDF thì Giang stage hồ sơ, chạy `submit`, tạo/push `submit-d25`; từng người nộp URL fork lên LMS.

Mốc 15:00/17:25 trong đề là giờ của buổi lab, không phải trạng thái đã đạt. Việc tạo tag/push và trực tiếp xem CVAT chưa được thực hiện trong lần rà soát này.

## 10. Cập nhật theo rubric và thứ tự làm tiếp (12/12/2026)

Ảnh rubric là nhận xét sơ bộ, chưa phải điểm chốt. Bản hiện tại đã sửa một số hồ sơ nhưng vẫn là **nộp tạm**. Các ưu tiên dưới đây bám theo tiêu chí và bằng chứng cần nộp:

| Ưu tiên | Tiêu chí / thiếu sót | Tình trạng sau chỉnh | Việc phải làm để chốt |
| ---: | --- | --- | --- |
| 1 | Chẩn đoán từng lô (27đ) | Code hiện so peer và lưu evidence từng lô; đã tái lập bốn ứng viên và không gắn cờ `lo2`/`lo5`. CVAT import khớp JSON nhưng chưa chứng minh box khớp vật. H4 `lo3` đạt rule phụ, chưa đạt H4 đăng ký. | Mở đúng các task fixed; trên từng lô ghi kết quả có frame/box, số đo, lô đối chiếu/Bảng 4.3 và camera/side view. Đối chiếu mã với Coach, gồm các trường hợp `L-NONE`/mẫu nhỏ. |
| 2 | Quyết định & QC (12đ) | `qc.csv` có 60 dòng, tối thiểu 8/lô, seed T12 và hash đúng; chưa xác nhận người chấm trực tiếp. `decision.md` đã sửa lời giải thích để khớp RUBRIC. | Xác nhận 60 dòng trên đúng tệp cuối; rà 19 box ít điểm và ít nhất hai nghi vấn lo6; tính công sửa so với nhãn tham chiếu; quyết định theo bảng điểm rubric. Nếu thiếu mẫu thì Hold + `qc_shortfall` và `root_cause`. |
| 3 | Công sửa (12đ) | `fix_log.csv` có 4 phép sửa, phạm vi/lý do/số trước-sau và box xác minh theo hồ sơ. Chưa có nhãn Coach để tính công gốc, công tham chiếu và tệp cuối theo công thức rubric. | Xin/nhận nhãn tham chiếu Coach; ghép BEV-IoU≥0,5 trong 50m, tính `0.3×xóa + thêm + 0.5×sửa`, rồi mức cải thiện cho từng lô đủ điều kiện. Kiểm dung sai từng phép sửa, cập nhật báo cáo bằng số đo thật. |
| 4 | Kế hoạch & ngân sách (8đ) | 36/40 trong CSV; audit plan ghi rõ giờ rà soát, nhưng chưa chứng minh giờ push bằng timestamp commit. H1–H4 khác code đã chạy. | Coach xác nhận mốc push theo GitHub; nhóm ghi giờ/lý do thay đổi tiêu chí trước lock và tổng lượt thực tế sau khi xác nhận. Không sửa thời gian quá khứ. |
| 5 | Báo cáo lỗi model/phiếu lỗi (13đ) | Báo cáo có bảng class×khoảng cách×lô, nguyên nhân đề xuất, 4 ticket. Đã bổ sung đối chiếu Day24 có số liệu của Quang. | P2/nhóm đối chiếu hai điểm yếu Day24 và các ví dụ ticket với hồ sơ nguồn; Coach xem lại ít nhất ba phiếu. Sửa mọi nguyên nhân nếu bằng chứng khác. |
| 6 | Script (15đ) | Code mới so liên lô, lưu evidence `L-NONE`, tái lập 516→395 cờ box, bốn ứng viên trước và zero sau. Guard và H4 phụ có giải thích; chưa xác nhận với đáp án Coach. | So từng lô với đáp án Coach: nêu mã bắt đúng, bỏ sót, cảnh báo nhầm, dùng evidence theo class và ví dụ truy vết; điều chỉnh nếu cần và ghi change log. |
| 7 | Slide & phản biện (8đ) | PDF có 5 trang và số cụ thể; đã bổ sung bài học Day24 vào báo cáo cá nhân, chưa có chất vấn thực tế. | Trong buổi phản biện, ghi câu hỏi, câu trả lời có số, điều chưa kiểm, vì sao giữ/đổi verdict. Cập nhật slide/report sau phản biện, dùng `verdict_revised.json` nếu đổi verdict. |
| 8 | Exit ticket (5đ) | Báo cáo Quang đã trả lời đủ ba câu; câu trả lời hiện dựa trên số có trong hồ sơ. | Quang xác nhận đó là câu trả lời của mình; P2/P3 nộp báo cáo cá nhân. Không điền trải nghiệm cá nhân thay người khác. |

### Bằng chứng Day 24 đã tìm thấy

Hồ sơ ở `../../lab24/K5-L2-DAY24-T12-CuboidChain/ket-qua/member_report_v0.md` và `member_report_v1.md` cho Quang (L1): vòng 1 có `24/82` lỗi tác giả, gồm `11/24 E8` và `7/24 E2`; vòng 2 có `2/80` lỗi (`0,25` lỗi/10 box, so với `2,93` vòng 1). Đã đưa đối chiếu này vào `model_defect_report.md` và báo cáo cá nhân. Bài học áp dụng cho Day25: kiểm camera khi đánh giá che khuất/box ma và kiểm side-view sau dịch Z. Đây không thay thế xác nhận chất lượng tệp Day25.

### Trình tự hoàn tất

1. Nhóm/P3 xác nhận nhật ký, thời gian push và quyết định H1–H4; ghi nhận sai khác có thật, không hồi tố.
2. Quang/P1 chốt script, tái lập sáu lô, cung cấp bằng chứng chẩn đoán từng lô; xác nhận 23 dòng QC `lo1`–`lo2` phản ánh lần xem thật.
3. P2 hoàn thiện T1 và tính công sửa; P2/P3 đối chiếu các ticket, các thành viên tự hoàn thành báo cáo cá nhân.
4. Cả nhóm mở CVAT/point cloud xem nghi vấn và xác nhận QC; chốt verdict theo rubric, cập nhật `decision.md`/`diagnosis.json` trước khóa.
5. Ghi chất vấn thật và bài học vào slide/report; chạy `lock`, tạo tag khóa; chỉ sau khi P2/P3 hoàn tất và checkpoint qua mới tạo tag submit. Nộp tạm hiện tại chưa yêu cầu tạo hai tag này.
