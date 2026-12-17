# S04-B02 [Dễ] Khung trang bằng thẻ ngữ nghĩa cho cửa hàng Ba Lô Mây Trắng

- Mức độ: Dễ (EASY) · Thời gian dự kiến: 25 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: Session 03 Lesson 03 (thẻ ngữ nghĩa); Session 01 Lesson 03 (liên kết tới `id` trong trang)

Tệp phát: `S04_B02.zip`, giải nén rồi mở thư mục `S04_B02/bai_02` (link tải gắn trên LMS)

## 1. Bối cảnh

Cửa hàng Ba Lô Mây Trắng bán ba lô vải cho sinh viên và muốn một cổng đăng ký và đặt hàng trực tuyến. Bài này đưa toàn bộ chữ (trừ biểu mẫu) vào một khung trang mà mỗi vùng có vai trò riêng: đọc cây phần tử là biết đâu là phần đầu trang, thanh điều hướng, nội dung chính, nội dung phụ, chân trang.

Cửa hàng, sản phẩm, người trong bài đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: bộ khung chuẩn đã xong (`lang="vi"`, bảng mã, viewport, tên trang). Phần `body` còn trống.
- `starter/noi_dung.txt`: toàn bộ chữ của trang. Dòng trong ngoặc đơn là ghi chú, không đưa vào trang.
- `kiem_tra.py`, ảnh mẫu `mau/chang_2_390.png`. Thư mục `cong_cu` nằm cạnh thư mục `bai_02`, giữ nguyên.

## 3. Việc cần làm

1. Đưa chữ trong `noi_dung.txt` vào phần thân trang, không đổi câu chữ, theo sơ đồ dưới đây. Sơ đồ nói vai trò của từng phần, bạn tự chọn thẻ. Biểu mẫu và phần "Tra cứu đơn hàng" **không** làm ở bài này.

   ```text
   body
     phần đầu trang hiển thị: tên cửa hàng, rồi thanh điều hướng (3 liên kết)
     nội dung chính: tiêu đề của trang, câu giới thiệu
       mục "Sản phẩm": một bài viết trọn ý về Ba lô Mây 20 (tiêu đề, hai đoạn văn)
       mục "Đăng ký và đặt mua": tiêu đề, một câu dẫn
     nội dung phụ "Lưu ý giao hàng": tiêu đề, ba lưu ý không có thứ tự
     chân trang: hai câu
   ```

2. Bốn vùng phần đầu trang, nội dung chính, nội dung phụ, chân trang nằm ngay trong `body`, theo đúng thứ tự trên. Mỗi mục, mỗi bài viết có tiêu đề của chính nó, đặt bên trong nó.
3. Dàn ý của trang:

   ```text
   Cổng đăng ký và đặt hàng trực tuyến
     Sản phẩm
       Ba lô Mây 20
     Đăng ký và đặt mua
     Lưu ý giao hàng
   ```

4. Thanh điều hướng có ba liên kết nhảy tới ba phần của chính trang này:

   | Chữ bấm | Nhảy tới | `id` của phần đích |
   |---|---|---|
   | Sản phẩm | mục "Sản phẩm" | `san-pham` |
   | Đặt mua | mục "Đăng ký và đặt mua" | `dat-mua` |
   | Lưu ý giao hàng | nội dung phụ | `luu-y` |

5. Không dùng `div` ở bất cứ đâu.

## 4. Kết quả mong đợi

Trang hiện các khối chữ xếp chồng, ba liên kết là ba dòng có chấm tròn đầu dòng. Bấm "Đặt mua" thì địa chỉ thêm `#dat-mua` và trang cuộn tới mục đó. Ngăn Accessibility cho thấy năm vai trò vùng: banner, navigation, main, complementary, contentinfo. Script báo mọi mục đạt.

![Kết quả mong đợi ở 390 px](mau/chang_2_390.png)

## 5. Tự kiểm trước khi nộp

Cách chạy script:

1. VS Code: File, Open Folder, mở thư mục `bai_02`.
2. Menu Terminal, New Terminal.
3. Gõ `python kiem_tra.py 2` rồi Enter. Windows báo không có lệnh `python` thì thử `py kiem_tra.py 2`; macOS thử `python3 kiem_tra.py 2`.

Sửa tới khi mọi mục đạt. Mở trang, F12, thẻ Elements, chọn từng vùng, mở ngăn Accessibility, đọc vai trò (Role) của nó. Gửi `index.html` tới trình kiểm W3C (`https://validator.w3.org/nu/`, chọn "file upload"): không lỗi, không cảnh báo.

Lỗi thường gặp:

- Viết `<head>` thay cho phần đầu trang hiển thị: `head` chỉ chứa thông tin cho trình duyệt, nằm ngoài `body`.
- Thanh điều hướng viết bằng `div class="menu"`: trang hiện y hệt, nhưng cây trợ năng chỉ còn 4 vùng.
- Tiêu đề "Sản phẩm" đặt ngay trên mục thay vì bên trong: mục không có tiêu đề của chính nó.
- `href="#datmua"` trong khi `id="dat-mua"`: bấm vào không nhảy tới đâu.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S04_B02` (ví dụ `CNTT1_IT104_S04_B02`). Gốc kho là nội dung thư mục `starter` sau khi làm: `index.html`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
