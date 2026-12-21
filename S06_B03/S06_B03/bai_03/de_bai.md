# S06-B03 [Trung bình] Khối tiêu đề lớn (hero) có đệm và bo góc cho Tiệm In Mực Tím

- Mức độ: Trung bình (MEDIUM) · Thời gian dự kiến: 15 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: bộ chọn lớp (Session 06 Lesson 03); tỷ lệ tương phản (Session 06 Lesson 02); bổ sung của bài: `padding`, `border-radius`

Tệp phát: `S06_B03.zip`, giải nén rồi mở thư mục `S06_B03/bai_03` (link tải gắn trên LMS)

## 1. Bối cảnh

Trang của Tiệm In Mực Tím (tiệm in nhỏ ở cổng sau trường) đã đúng màu và phông. Giờ chị chủ tiệm muốn khối đầu trang thật nổi bật: nền tím mực, tiêu đề lớn màu trắng, câu dẫn tím nhạt, chữ không dính sát mép nền và góc bo tròn. Tiệm, nhân vật, câu chữ đều là hư cấu.

## 2. Bạn nhận được

- `starter/`: dự án đã có `index.html` đủ nội dung, các lớp đã gắn (khối tiêu đề lớn là `section class="hero"`, tiêu đề `h1 class="hero-title"`, câu dẫn `p class="hero-subtitle"`), ba thẻ nhúng Google Fonts, và `css/style.css` đã có quy tắc màu, phông cho `body`, `.site-name`, `nav a`, `h2`, `footer`.
- `ban_giao_thiet_ke/thiet_ke.md`: bản thiết kế. `noi_dung.txt`: chữ của trang.
- `kiem_tra.py`: script tự kiểm.

## 3. Việc cần làm

1. Đọc dòng Hero, Hero / Title, Hero / Subtitle ở mục 3 của `thiet_ke.md`.
2. Viết quy tắc `.hero`: nền, đệm, bo góc, căn chữ.
3. Viết quy tắc `.hero-title`: phông, cỡ chữ, dòng cao, màu chữ.
4. Viết quy tắc `.hero-subtitle`: cỡ chữ, màu chữ.

**Hai thuộc tính mới của bài (dạng đơn giản nhất):**

| Thuộc tính | Ý nghĩa | Cách viết trong bài này |
|---|---|---|
| `padding` (đệm) | Khoảng trống giữa chữ và mép nền của phần tử; nền phủ cả phần đệm | Một giá trị (bốn phía bằng nhau): `padding: 16px;` Hai giá trị (trên dưới, rồi trái phải): `padding: 40px 24px;` |
| `border-radius` (bo góc) | Bo tròn bốn góc của nền và viền | Một giá trị px: `border-radius: 16px;` |

Lưu ý: không dùng ba, bốn giá trị, giá trị âm hay đơn vị khác `px`; không dùng `margin`, `width`, `!important`, bộ chọn theo `id`.

## 4. Kết quả mong đợi

Khối tím bo góc, chữ căn giữa; tiêu đề lớn trắng 32px, câu dẫn tím nhạt 18px. Hai nút lúc này còn là liên kết xanh gạch chân trên nền tím, gần như không đọc được: đó là việc của bài nút, không phải lỗi của bài này. Script báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mong đợi, 390 px](mau/ket_qua_390.png)

## 5. Tự kiểm trước khi nộp

Cách chạy script: (1) VS Code, File > Open Folder, chọn thư mục `bai_03`; (2) Terminal > New Terminal; (3) gõ lệnh dưới rồi Enter. Windows báo không có `python` thì thử `py`, macOS thử `python3`.

```text
python kiem_tra.py 4
```

- Script báo mọi mục đạt.
- Chọn khối tiêu đề lớn, ngăn Computed: `padding-top` 40px, `padding-left` 24px, `border-top-left-radius` 16px.
- Chọn câu dẫn, bấm ô màu của `color` trong ngăn Styles: tương phản khoảng 8,45 : 1.

Lỗi thường gặp:

- `padding: 40 24px;`: thiếu đơn vị, trình duyệt bỏ cả khai báo.
- Tô tiêu đề lớn bằng quy tắc `h1`: thành phần Hero không dùng lại được ở trang khác.
- Thêm `margin: 0;` cho đẹp: chưa dùng ở bài này.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S06_B03` (ví dụ `CNTT1_IT104_S06_B03`). Gốc kho là các tệp trong `starter`: `index.html`, `css/style.css`, `images/quay-in.png`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
