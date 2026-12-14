## N3. Lịch tập của câu lạc bộ cầu lông

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: ba phần của bảng, gộp hàng, gộp cột, đếm số cột từng hàng (Lesson 04)

**Bối cảnh.** Câu lạc bộ cầu lông muốn đưa tờ lịch tập dán ở nhà thi đấu lên trang. Bản dựng trước bị lệch cột: tên người phụ trách buổi thứ Năm trôi sang một cột không có tên, hai thành viên mới đến nhầm sân.

**Giao diện mẫu.** Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây (kể cả tên trên tab). Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu N3 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất (có sẵn) |
| 2 | Tiêu đề mục (có sẵn) |
| 3 | Phần đầu bảng: hàng tên cột |
| 4 | Phần thân bảng: ba buổi tập, có ô cao hai hàng |
| 5 | Phần chân bảng: ghi chú rộng cả bốn cột |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu N3 ở 1280 px](mau/mau_1280.png)

Sơ đồ ô của bảng (viền và nền vàng chỉ để bạn nhìn rõ từng ô, ô nền vàng là ô gộp; bài nộp không có viền):

![Sơ đồ ô của bảng bài N3](mau/so_do_o.png)


**Yêu cầu.** Dựng bảng lịch tập đúng như tờ lịch:

- Hàng tên cột, các hàng buổi tập và hàng ghi chú thuộc ba phần khác nhau của bảng.
- Thứ Ba và thứ Năm tập cùng sân: chữ "Sân số 2" chỉ viết một lần, trong một ô cao hai hàng.
- Ghi chú nằm trong một ô rộng hết bề ngang bảng.
- Mọi hàng chiếm đúng 4 cột.

Tệp phát: `N3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (có khung và tiêu đề). Tờ lịch:

| Buổi | Giờ | Sân | Người phụ trách |
|---|---|---|---|
| Thứ Ba | 18 giờ | Sân số 2 | Minh |
| Thứ Năm | 19 giờ | (chung ô với hàng trên) | Hà |
| Thứ Bảy | 7 giờ | Sân số 1 | Minh |
| Nghỉ tập khi nhà thi đấu có giải. (một ô rộng cả 4 cột) | | | |

**Đầu ra.** Tệp `index.html`. Ví dụ đếm cột cho hàng thứ Năm: 3 ô viết trong hàng + 1 cột do ô "Sân số 2" trải xuống = 4 cột.

**Tự kiểm.** Trong thư mục `N3`, chạy `python kiem_tra.py`.
