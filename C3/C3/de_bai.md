## C3. Biển thông báo của gian hàng hạt giống

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `justify-content`, `align-items`, căn giữa hai chiều, vì sao hộp cần cao hơn nội dung (Lesson 03)

**Bối cảnh.** Gian hàng hạt giống Hạt Mầm nghỉ bán một tuần và đặt thông báo ở đầu trang. Hiện thông báo là một khung thấp, chữ dính lên mép trên; dòng "Cập nhật lúc 8 giờ sáng" nằm lẫn trong khung trắng bên dưới. Chủ gian muốn thông báo nằm chính giữa một khung cao, còn dòng cập nhật dồn về góc dưới bên phải của ô của nó.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C3, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.notice` | Hộp linh hoạt cao 12rem; đoạn thông báo nằm giữa theo cả chiều ngang lẫn chiều dọc |
| `.corner-note` | Hộp linh hoạt cao 6rem; dòng cập nhật sát mép phải và mép dưới của vùng nội dung |

Không dùng `position` để căn.

Tệp phát: `C3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở 390 px: `.notice` cao 192 px, đoạn thông báo cao 128 px, khoảng trống phía trên và phía dưới đoạn bằng nhau (14 px mỗi phía trong vùng nội dung của khung).

**Tự kiểm.** Trong thư mục `C3`, chạy `python kiem_tra.py`.
