# S10-B02 [Dễ] Hộp thẻ sản phẩm: đệm, viền, bo góc và ảnh giữ tỷ lệ cho Ô Mưa Phùn

- Mức độ: Dễ (EASY) · Thời gian dự kiến: 15 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: đệm, viền, bo góc, lề; ảnh `width: 100%` giữ tỷ lệ bằng `height: auto` (Session 07 Lesson 02; buổi thực hành Session 08)

Tệp phát: `S10_B02.zip`, giải nén rồi mở thư mục `S10_B02/bai_02` (link tải gắn trên LMS)

## 1. Bối cảnh

Ô Mưa Phùn là cửa hàng trực tuyến nhỏ bán ô, áo mưa và đồ đi mưa cho sinh viên ở ký túc xá. Trang chủ đã có phông, màu và thanh điều hướng. Tám sản phẩm nổi bật vẫn là chữ và ảnh trần: ảnh to hơn màn hình điện thoại, không có khung. Việc của bạn: làm mỗi sản phẩm thành một thẻ gọn gàng, ảnh vừa thẻ và đúng tỷ lệ. Cửa hàng, sản phẩm, giá đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đủ nội dung và tên lớp, đã nhúng phông Quicksand, Mulish và nối `css/style.css`.
- `starter/css/style.css`: đã có phần bộ nhận diện (`*`, `body`, tiêu đề) và phần đầu trang (logo, menu, ô tìm kiếm, nút Giỏ hàng). Giữ nguyên, viết tiếp ở cuối tệp.
- `starter/images/`: 8 ảnh sản phẩm (480 x 360).
- `ban_giao_thiet_ke/thiet_ke.md`: bản bàn giao của người thiết kế. Chỉ đọc.
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_02`).
- `mau/chang_3_390.png`: ảnh mẫu kết quả.

## 3. Việc cần làm

Viết sáu quy tắc theo các dòng của mục 4 trong `thiet_ke.md`:

1. Quy tắc `main` theo dòng `main` (nội dung chính).
2. Quy tắc `.product-card` theo dòng Product Card: **chỉ** phần Hộp và Nền (đệm, viền, bo góc, nền). Chưa viết phần co giãn của cột "Xếp".
3. Quy tắc `.product-card img` theo dòng ảnh sản phẩm: rộng 100%, cao tự động.
4. Ba quy tắc `.product-name`, `.product-desc`, `.product-price` theo ba dòng Product Name, Product Desc, Product Price.

Vì sao cần `height: auto`: ảnh trong HTML có `width="480"` và `height="360"`. Khi CSS đặt `width: 100%`, trình duyệt vẫn giữ chiều cao 360 px của thuộc tính `height` nếu bạn không ghi `height: auto`, nên ảnh bị kéo méo. `height: auto` cho trình duyệt tính chiều cao theo tỷ lệ 480 : 360 của ảnh.

## 4. Kết quả mong đợi

- Tám thẻ vẫn chồng dọc, mỗi thẻ có nền trắng, viền nhạt, góc bo, rộng hết bề ngang nội dung.
- Ở 390 px hết cuộn ngang vì ảnh đã co theo thẻ; ảnh giữ tỷ lệ 4 : 3.
- `python kiem_tra.py 3` báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mẫu, 390 px](mau/chang_3_390.png)

## 5. Tự kiểm trước khi nộp

1. Chạy `python kiem_tra.py 3`. Script kiểm cả phần nhận diện và phần đầu trang có sẵn, nên lỡ làm hỏng phần cũ bạn biết ngay.
2. Trình kiểm W3C cho `index.html` (`https://validator.w3.org/nu/`, "file upload") và trình kiểm CSS cho `css/style.css` (`https://jigsaw.w3.org/css-validator/`, "by file upload"): không lỗi.
3. F12, chọn một ảnh, ngăn Computed: `width` và `height` có tỷ lệ 4 : 3. Bật chế độ thiết bị 390 px: không phải cuộn ngang.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_02`.
2. Chọn Terminal > New Terminal.
3. Gõ lệnh rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py 3`; macOS thử `python3 kiem_tra.py 3`.

Lỗi thường gặp:

- Thiếu `height: auto` cho ảnh: ở 390 px ảnh rộng khoảng 300 px nhưng vẫn cao 360 px, sản phẩm méo.
- `padding: 16;` thiếu đơn vị, hoặc `border: 1px #d3dde6;` thiếu kiểu nét: thẻ mất đệm hoặc mất viền.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S10_B02` (ví dụ `CNTT1_IT104_S10_B02`). Ở gốc kho có thư mục `starter` gồm `index.html`, `css/style.css`, `images/`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
