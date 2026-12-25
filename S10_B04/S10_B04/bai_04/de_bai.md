# S10-B04 [Trung bình] Lưới tám thẻ sản phẩm tự xuống dòng, co giãn cho Ô Mưa Phùn

- Mức độ: Trung bình (MEDIUM) · Thời gian dự kiến: 25 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: hộp linh hoạt nhiều dòng; kích thước cơ sở, hệ số giãn, hệ số co của phần tử con (Session 09 Lesson 02, 03)

Tệp phát: `S10_B04.zip`, giải nén rồi mở thư mục `S10_B04/bai_04` (link tải gắn trên LMS)

## 1. Bối cảnh

Ô Mưa Phùn là cửa hàng trực tuyến nhỏ bán ô, áo mưa và đồ đi mưa cho sinh viên ở ký túc xá. Trang chủ đã có phần đầu trang và tám thẻ sản phẩm đẹp, nhưng tám thẻ vẫn chồng dọc: trên máy tính mỗi thẻ rộng hết màn hình. Chủ cửa hàng muốn tám sản phẩm xếp thành lưới đẹp trên mọi màn hình. Cửa hàng và mọi tên trong bài là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đủ nội dung và tên lớp, đã nhúng phông và nối `css/style.css`.
- `starter/css/style.css`: đã có bộ nhận diện, phần đầu trang và kiểu của thẻ sản phẩm (đệm, viền, bo góc, ảnh, tên, mô tả, giá). Giữ nguyên, viết thêm.
- `starter/images/`: 8 ảnh sản phẩm.
- `ban_giao_thiet_ke/thiet_ke.md`: bản bàn giao của người thiết kế. Chỉ đọc.
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_04`).
- `mau/chang_4_390.png`: ảnh mẫu kết quả.

## 3. Việc cần làm

Mục tiêu: các thẻ cùng dòng rộng bằng nhau và lấp kín hàng, cách nhau 24 px theo cả chiều ngang và chiều dọc; số thẻ mỗi dòng tự đổi theo bề rộng màn hình, không cần media query.

**Hộp cha lo xếp hàng, phần tử con lo co giãn.** Dòng Product Grid của bản vẽ ghi cách xếp của hộp cha. Dòng Product Card ghi phần của con:

| Bản vẽ ghi | Khai báo trên thẻ | Ý nghĩa ở lưới này |
|---|---|---|
| kích thước cơ sở 240px | `flex-basis: 240px` | Trình duyệt xếp thử mỗi thẻ rộng 240 px; dòng hết chỗ cho thêm một thẻ 240 px (cộng khoảng cách 24 px) thì thẻ đó xuống dòng |
| hệ số giãn 1 | `flex-grow: 1` | Chỗ còn thừa cuối mỗi dòng chia đều cho các thẻ trên dòng đó: thẻ rộng hơn 240 px và lấp kín hàng |
| hệ số co 1 | `flex-shrink: 1` (mặc định) | Màn hình hẹp hơn 240 px thì thẻ được co lại, không tràn |

Ba dòng này viết gọn thành một: `flex: 1 1 240px;`. Viết gọn hay viết ba dòng đều đúng.

1. Viết quy tắc `.product-grid` theo dòng Product Grid của mục 4 trong `thiet_ke.md`.
2. Thêm phần co giãn vào **đầu** quy tắc `.product-card` đã có (bố cục đứng trước hộp).
3. Không đặt `width` hay lề cho thẻ.

## 4. Kết quả mong đợi

Số đo trên lời giải mẫu:

| Bề rộng | Thẻ mỗi dòng | Bề rộng một thẻ |
|---|---|---|
| 390 px | 1 | 342 px |
| 768 px | 2 | 348 px |
| 1280 px | 4 | 290 px |

Ở cả ba bề rộng mọi dòng đều đủ thẻ (8 chia hết cho 1, 2, 4). `python kiem_tra.py 4` báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mẫu, 390 px](mau/chang_4_390.png)

## 5. Tự kiểm trước khi nộp

1. Chạy `python kiem_tra.py 4`.
2. Trình kiểm W3C cho `index.html` (`https://validator.w3.org/nu/`, "file upload") và trình kiểm CSS cho `css/style.css` (`https://jigsaw.w3.org/css-validator/`, "by file upload"): không lỗi.
3. Chế độ thiết bị, đổi bề rộng 390, 768, 1280 px, đếm số thẻ mỗi dòng. Chọn một thẻ, ngăn Computed: đọc `flex-grow`, `flex-shrink`, `flex-basis`.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_04`.
2. Chọn Terminal > New Terminal.
3. Gõ lệnh rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py 4`; macOS thử `python3 kiem_tra.py 4`.

Lỗi thường gặp:

- Đặt `display: flex` cho `.product-card` thay cho `.product-grid`: tám thẻ vẫn chồng dọc, còn bên trong mỗi thẻ ảnh và chữ xếp thành hàng ngang.
- `flex: 1;` thay cho `flex: 1 1 240px;`: kích thước cơ sở thành 0, ở 1280 px cả 8 thẻ chen một dòng, mỗi thẻ chỉ 133 px.
- `width: 240px;` thay cho co giãn: thẻ không giãn, cuối mỗi dòng còn một khoảng trống.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S10_B04` (ví dụ `CNTT1_IT104_S10_B04`). Ở gốc kho có thư mục `starter` gồm `index.html`, `css/style.css`, `images/`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
