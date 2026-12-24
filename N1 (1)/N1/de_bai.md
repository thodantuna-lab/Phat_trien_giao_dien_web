## N1. Nhãn giống hoa làm trang trại cuộn ngang

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `flex-wrap`, `gap` hai giá trị, vì sao `gap` thay lề, đo số dòng ở hai bề rộng (Lesson 01, Lesson 02)

**Bối cảnh.** Trang trại hoa hướng dương Nắng Mai nhờ một bạn làm thử bố cục. Bạn ấy đã bật hộp linh hoạt cho danh sách tám giống hoa và dùng lề phải, lề dưới để tách các nhãn, nhưng ở điện thoại trang bị kéo ngang và nhãn bị bóp thành cột chữ hẹp. Thanh điều hướng thì vẫn là danh sách dọc có dấu chấm.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N1, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N1, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`:

| Bộ chọn | Hiển thị cần có |
|---|---|
| Danh sách trong `.site-nav` | Hộp linh hoạt, liên kết nằm theo hàng và tự xuống dòng; 1.5rem giữa hai liên kết cùng dòng, 0.5rem giữa hai dòng; bỏ vùng đệm trái và dấu đầu dòng |
| `.variety-list` | Các nhãn tự xuống dòng; khoảng cách 0.5rem cả hai chiều; các nhãn không còn lề |

Tệp phát: `N1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa và `tra_loi.md` ghi: (1) số dòng của danh sách điều hướng và danh sách nhãn ở 390 px và 1280 px, đo bằng `y` của từng mục trong DevTools; (2) vì sao danh sách nhãn lúc đầu làm trang cuộn ngang (một câu). Đối chiếu: ở 390 px điều hướng chiếm 2 dòng (3 liên kết rồi 1 liên kết), ở 1280 px một dòng.

**Tự kiểm.** Trong thư mục `N1`, chạy `python kiem_tra.py`.
