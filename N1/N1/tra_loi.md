| Đo | Trước khi sửa | Sau khi sửa |
|---|---|---|
| Bề rộng `main` | 960 px | 351 px |
| Bề rộng khung đặt lịch tính đến viền | 1012 px | 351 px |
| Mép phải khung đặt lịch (lề trái của nó cộng bề rộng tính đến viền) so với mép màn hình 390 px | 1012 px | 370.5 px |
| Có phải kéo ngang mới đọc hết trang | Có | Không |
| `font-size` của `h1` ở cỡ Trung bình / cỡ Lớn | 480 px / 600 px | 30 px / 37.5 px |

Khung đặt lịch rộng `100%` mà vẫn tràn ở phiên bản trước vì `main` có bề rộng cố định và `.booking-box` dùng mô hình nội dung, nên phần đệm và viền được cộng thêm vào `width: 100%`. Đồng thời chưa có `box-sizing: border-box`, nên phần tử lớn hơn bề rộng khung cha.

Đệm, lề và viền giữ `px` vẫn ổn khi chữ lớn theo cài đặt vì chúng là khoảng trống và đường viền cố định, không cần phóng to theo cỡ chữ; chỉ các kích thước chữ được đặt bằng `rem` để nhận cỡ chữ do người đọc chọn.
