
# Báo cáo cá nhân Day 25 — Nguyễn Viết Quang

- MSSV 2A202603056, nhóm T12, vai P1.
- Bản nộp tạm ngày 11/12/2026; rà soát theo rubric ngày 12/12/2026. Những phần quan sát cá nhân còn thiếu được ghi rõ để bổ sung.

## Phần việc đã thực hiện trong phiên rà soát

Tôi nhận bàn giao script và hồ sơ nhóm do Nguyễn Trường Giang đưa lên GitHub, trong đó commit 35602f4 có phần code/báo cáo của P1. Tôi chạy lại script trên đủ sáu lô, so báo cáo trước và sau sửa, kiểm nhật ký và QC. Kết quả tái lập khớp hồ sơ nhóm, có 516 dòng cờ trước sửa và 395 sau sửa. Bốn cảnh báo ban đầu là lo1 L-XY, lo3 L-YAW, lo4 L-SIZE, lo6 L-Z. Sau sửa các rule hiện tại không gắn cờ cấp lô.

Tôi nhập nhãn fixed vào các task CVAT mới và chạy lệnh kiểm import. Các task 8, 9, 10, 11 có lần lượt 220, 183, 170, 192 box và khớp JSON về frame/hình học. Khi kiểm ảnh camera, tôi thấy nhiều box lệch khỏi vật. Phiên rà soát dựng lại phép chiếu dùng hiệu chuẩn từng camera để đối chiếu. Cần kiểm tra thêm lớp hiển thị camera trong CVAT.

Có 19 box dưới năm điểm LiDAR trên bốn lô fixed trong bán kính 50 m. Tôi đã tạo bản thử xóa hai Car pp_id 818/828 ở lo6/s04f47, còn 190 box. Kiểm tra lại cho thấy vùng box 828 trên ảnh có xe trắng, nên bản thử còn cần đánh giá. Hồ sơ tạm giữ bản lo6 192 box.

Bản code hiện tại đã được cải thiện để so từng class với các lô khác, lưu evidence cả khi `L-NONE`, và tách tín hiệu H4 đăng ký khỏi chỉ số yaw phụ. Chạy lại cho bốn ứng viên `lo1/lo3/lo4/lo6`, không cảnh báo `lo2/lo5`; sau sửa không còn cờ cấp lô. H4 đăng ký của `lo3` chỉ đạt `7/17 = 41,2%`, nên tín hiệu `8/9` cặp song song cùng phía được ghi riêng và cần camera xác nhận. Bộ kiểm tra hồ sơ cũng đã được sửa để nhận MSSV chữ-số; checkpoint script qua.

## Nhận xét theo các chặng

| Chặng | Nhận xét trong phiên này | Cần bổ sung |
| --- | --- | --- |
| T1 | Nhận báo cáo mốc đối chiếu từ phần P2. | Chưa đo lại độc lập trong phiên này. |
| Vòng 1, lo1/lo2 | Tái lập lo1 L-XY, lo2 L-NONE theo script. Lo1 sau dịch có chỉ số Cyclist XY cải thiện. | Xác nhận quan sát từng mẫu và giới hạn class ít box. |
| Vòng 2, lo5/lo6 | Lo5 giữ gốc theo hồ sơ. Lo6 đã hạ 0,45 m và không còn cờ cấp lô theo script. | Xác nhận các dòng P1 trong nhật ký và trường hợp nghi E6. |
| Vòng 3, lo3/lo4 | File fixed khớp phép xoay Cyclist và scale Car được ghi trong log. | Camera xác nhận đầu–đuôi Cyclist và các mẫu độc lập sau sửa. |
| Cảnh báo nghi nhầm | Hồ sơ nêu Pedestrian lo5 đứng ở mặt đỡ cao hơn ground quanh box. | Cần kiểm quan sát trực tiếp trước khi xác nhận nguyên nhân địa hình. |
| Box ban đầu định giữ rồi phải sửa | Chưa có ca cá nhân xác nhận đầy đủ trong phiên rà soát. | Bổ sung một ca thực tế theo phiếu cá nhân. |

## Điều còn thiếu và nhận xét thay đổi

Tôi cần phân biệt số liệu tái lập, nhật ký đã nhận và việc trực tiếp mở box. Chưa xác nhận đủ 23 mẫu QC được giao lo1/lo2 trong phiên này. Code đã thêm phép so liên lô và guard, nhưng vẫn có điều chỉnh so với tiêu chí gốc; các điều chỉnh được ghi ở `ket-qua/audit_plan.md` và `ket-qua/script_note.md`. Còn cần Coach đối chiếu đúng/sai của bốn cờ và cần xác nhận thủ công box.

Sau khi thử xóa box ít điểm, tôi thấy cần đối chiếu vật thật và che khuất trước khi chấp nhận bản sửa. Số điểm thấp hoặc score thấp cần được xem cùng camera/point cloud. Phần tự đối chiếu đáp án và phản biện sẽ bổ sung khi có thông tin từ Coach.

## Đối chiếu với Day 24 của tôi

Trong báo cáo T12 Day 24 (`lab24/K5-L2-DAY24-T12-CuboidChain/ket-qua/member_report_v0.md`, `member_report_v1.md`), phần L1 của tôi có `24` lỗi trên `82` box ở vòng 1; `11/24` là lỗi thuộc tính che khuất `E8`, `7/24` là `E2`. Sau vòng 2 còn `2` lỗi trên `80` box, tức `0,25` lỗi/10 box so với `2,93` ở vòng 1. Bài học áp dụng cho Day 25 là phải dùng camera để phân biệt vật bị che với box ma, và kiểm đáy bằng view cạnh sau khi sửa cao độ.

Liên hệ Day 25: `lo6` có `Car med_dz +0,518 m` và `Cyclist +0,555 m`, sau dịch `dz=-0,45 m` còn `+0,068 m` và `+0,105 m`; số liệu này ủng hộ phép sửa nhưng chưa thay cho xác nhận mẫu. Tương tự, 30 cờ E6 sau sửa là các trường hợp cần xem, không đồng nghĩa 30 box ma. Tôi chưa hoàn tất phần quan sát độc lập và chưa có kết quả chất vấn của Coach; không ghi những việc đó như đã làm.

## Ba câu exit ticket

1. Lỗi cả lô là cùng kiểu sai lệch lặp trên nhiều box. Ví dụ L-Z của lo6 có Car median đáy trừ ground +0,518 m trước sửa và +0,068 m sau hạ 0,45 m. Một box E2 riêng cần được xét với mặt đỡ tại vật và không tự kết luận cả lô.
2. Giữ phép sửa khi số đo cải thiện và ít nhất hai box khác mẫu chọn tham số khớp vật thật. Với lo6, median dz cải thiện là bằng chứng số; hai mẫu xác minh trong hồ sơ là s01f56/p3 và s04f47/p1, cần xác nhận việc quan sát. Nếu làm vật thật lệch hơn thì hoàn tác bản thử. Hai box 818/828 hiện vẫn ở giai đoạn đánh giá.
3. Nếu lô chỉ còn bảy box đủ điều kiện QC thì xem hết bảy box, chọn Hold và ghi lý do vào qc_shortfall trong diagnosis.json. Điền root_cause phù hợp khi phán quyết cuối là Hold.
