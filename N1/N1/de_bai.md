## N1. Trang tiêm phòng thú cưng bị cuộn ngang

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `%` cho bề rộng, `rem` cho chữ (Lesson 01); `box-sizing: border-box`, căn giữa khối (Lesson 02)

**Bối cảnh.** Phòng khám thú y Đuôi Ngắn có trang lịch tiêm phòng dựng trên máy tính để bàn. Trên điện thoại phải kéo ngang mới thấy cột giá; một bác đặt Cỡ chữ: Lớn mà chữ vẫn nhỏ. Bác sĩ muốn trang vừa mọi màn hình, chữ lớn theo cài đặt, ở cỡ Trung bình trông như cũ.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N1, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N1, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css` (không sửa HTML):

- Trang không cuộn ngang ở 390 px và 1280 px: nội dung chính rộng 90% phần tử cha, nằm giữa; thêm quy tắc đầu tệp để mọi `width` tính cả đệm và viền. Quy tắc `.booking-box` giữ nguyên.
- Mọi `font-size` đổi sang `rem`, đúng cỡ hiện tại ở cỡ chữ Trung bình. Đệm, lề, viền giữ `px`.

Tệp phát: `N1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** `css/style.css` và `tra_loi.md` gồm bảng dưới (đo trước và sau khi sửa, chế độ thiết bị 390 px) và hai câu: vì sao khung đặt lịch rộng 100% mà vẫn tràn; vì sao đệm, viền giữ `px` vẫn ổn khi chữ lớn theo cài đặt.

| Đo | Trước khi sửa | Sau khi sửa |
|---|---|---|
| Bề rộng `main` | 960 px | ... |
| Bề rộng khung đặt lịch tính đến viền | ... | ... |
| Mép phải khung đặt lịch (lề trái của nó cộng bề rộng tính đến viền) so với mép màn hình 390 px | ... | ... |
| Có phải kéo ngang mới đọc hết trang | Có | ... |
| `font-size` của `h1` ở cỡ Trung bình / cỡ Lớn | ... | ... |

**Tự kiểm.** Trong thư mục `N1`, chạy `python kiem_tra.py`.
