## N4. Thời khóa biểu của lớp

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: ô tiêu đề của hàng và của cột, gộp hàng và gộp cột trong cùng một bảng (Lesson 04)

**Bối cảnh.** Lớp CNTT1 gửi thời khóa biểu vào nhóm bằng một tấm ảnh chụp mờ, không tìm kiếm hay sao chép chữ được; tuần trước nửa lớp vào nhầm tiết thể dục. Lớp cần thời khóa biểu là một bảng thật.

**Giao diện mẫu.** Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây (kể cả tên trên tab). Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu N4 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất (có sẵn) |
| 2 | Đầu bảng: hàng tên cột |
| 3 | Thân bảng: các hàng còn lại, chữ đậm là ô gọi tên hàng |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu N4 ở 1280 px](mau/mau_1280.png)

Sơ đồ ô của bảng (viền và nền vàng chỉ để bạn nhìn rõ từng ô, ô nền vàng là ô gộp; bài nộp không có viền):

![Sơ đồ ô của bảng bài N4](mau/so_do_o.png)


**Yêu cầu.** Dựng bảng theo lưới ô dưới đây (5 cột):

- Hàng tên cột ở đầu bảng, các hàng còn lại ở thân bảng.
- Ô gọi tên một buổi hoặc một tiết là ô gọi tên hàng, không phải dữ liệu.
- "Sáng" bao hai tiết đầu: một ô cao hai hàng.
- "Nghỉ trưa": một ô dữ liệu rộng cả bảng. Nó là ô dữ liệu vì chỉ là nội dung của một khung giờ, không gọi tên hàng hay cột nào; còn "Sáng", "Chiều" và "Tiết ..." gọi tên những hàng bên cạnh nên là ô tiêu đề.
- Chiều thứ Hai và thứ Tư cùng là "Tự học ở thư viện": một ô rộng hai cột.

Tệp phát: `N4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (có khung và tiêu đề). Lưới ô:

| Buổi | Tiết | Thứ Hai | Thứ Tư | Thứ Sáu |
|---|---|---|---|---|
| Sáng | Tiết 1 và 2 | Toán | Tin học | Toán |
| (chung ô "Sáng") | Tiết 3 và 4 | Tiếng Anh | Thể dục | Tin học |
| Nghỉ trưa (một ô rộng 5 cột) | | | | |
| Chiều | Tiết 5 và 6 | Tự học ở thư viện (rộng 2 cột) | | Sinh hoạt lớp |

**Đầu ra.** Tệp `index.html`. Ví dụ đếm cột cho hàng "Tiết 3 và 4": 4 ô viết trong hàng + 1 cột do ô "Sáng" trải xuống = 5 cột.

**Tự kiểm.** Trong thư mục `N4`, chạy `python kiem_tra.py`.
