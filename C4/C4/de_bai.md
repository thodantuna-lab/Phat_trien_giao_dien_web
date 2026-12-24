## C4. Bảng giá và thanh liên hệ của tiệm cắt tóc

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `justify-content` (`space-between`, `space-evenly`), `align-items: center` (Lesson 03)

**Bối cảnh.** Tiệm cắt tóc Tông Đơ Vàng niêm yết năm dịch vụ. Trên trang, giá nằm ngay dưới tên dịch vụ nên khách phải đọc từng cặp. Chủ tiệm muốn tên dịch vụ ở sát mép trái, giá ở sát mép phải, hai bên thẳng giữa nhau dù tên dịch vụ dài hai ba dòng. Ba nút liên hệ nhanh ở cuối trang cần cách đều nhau, khoảng ở hai mép cũng bằng khoảng giữa các nút.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C4, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C4, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.price-row` | Hộp linh hoạt: tên dịch vụ sát mép trái, giá sát mép phải, cùng tâm theo chiều dọc |
| `.contact-bar` | Hộp linh hoạt: ba nút cách đều, khoảng ở hai mép bằng khoảng giữa các nút |

Tệp phát: `C4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở 1280 px: giá "70.000đ" rộng 61 px, `x` = 1203, mép phải trùng mép phải của dòng (1264); ở 390 px thanh liên hệ có bốn khoảng bằng nhau (23.9 px).

**Tự kiểm.** Trong thư mục `C4`, chạy `python kiem_tra.py`.
