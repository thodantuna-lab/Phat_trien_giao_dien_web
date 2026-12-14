## N1. Trang thông báo chuyến dã ngoại của lớp

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: dựng cả trang từ tệp trống: bộ khung, tiêu đề ba cấp, danh sách, nhấn mạnh, trích dẫn (Lesson 02, 03)

**Bối cảnh.** Lớp CNTT1 sắp đi dã ngoại. Thông tin nằm rải trong nhóm chat nên tuần nào cũng có bạn hỏi lại giờ tập trung; năm ngoái ba bạn đóng tiền muộn, lớp phải đổi xe. Lớp trưởng gom nội dung vào một tệp văn bản, nhờ bạn dựng thành trang để ghim lên nhóm.

**Giao diện mẫu.** Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây (kể cả tên trên tab). Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu N1 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất |
| 2 | Đoạn mở đầu; chỉ cụm ghi hạn đóng tiền in đậm |
| 3 | Mục lớn và ba mốc đánh số |
| 4 | Mục lớn có hai mục con bên dưới |
| 5 | Mục con và danh sách chấm tròn |
| 6 | Mục con và danh sách chấm tròn |
| 7 | Mục lớn và một đoạn văn |
| 8 | Một đoạn dẫn, bên dưới là lời trích dẫn (thụt vào) |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu N1 ở 1280 px](mau/mau_1280.png)


**Yêu cầu.** Từ tệp trống, dựng trang HTML chuẩn chứa đủ nội dung của `noi_dung.txt`, không đổi câu chữ:

- Ba mục lớn: "Lịch trình", "Chuẩn bị", "Chi phí". "Chuẩn bị" có hai mục con: "Đồ cá nhân", "Đồ dùng chung của tổ".
- Lịch trình là ba mốc nối tiếp theo thời gian; hai nhóm đồ thì thứ tự không quan trọng.
- Trong câu hạn đóng tiền, chỉ cụm ghi ngày hạn là điều không được bỏ qua.
- Lời nhắn của lớp trưởng là câu chép nguyên văn từ nơi khác.

Tệp phát: `N1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (trống), `starter/noi_dung.txt`.

**Đầu ra.** Tệp `index.html`. Ví dụ: đọc riêng các tiêu đề ra dàn ý

```text
Dã ngoại Đồi Thông Reo
  Lịch trình
  Chuẩn bị
    Đồ cá nhân
    Đồ dùng chung của tổ
  Chi phí
```

**Tự kiểm.** Trong thư mục `N1`, chạy `python kiem_tra.py`.
