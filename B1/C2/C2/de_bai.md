## C2. Nội quy phòng trọ

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: tiêu đề, đoạn văn, danh sách, nhấn mạnh, đường kẻ ngang (Lesson 03)

**Bối cảnh.** Bốn bạn phòng 204 thống nhất nội quy qua tin nhắn; bạn Duy dán nguyên vào `index.html`. Mở trang, mười một dòng dính thành một khối: người mới không biết việc nào phải làm theo trình tự, điều nào bị cấm, nên vẫn quên khóa cửa.

**Giao diện mẫu.** Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây (kể cả tên trên tab). Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu C2 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất |
| 2 | Mục lớn đầu tiên và ba món ngang hàng (chấm tròn) |
| 3 | Mục lớn thứ hai và ba việc làm lần lượt (đánh số) |
| 4 | Đoạn riêng, in đậm vì là điều không được bỏ qua |
| 5 | Đường kẻ ngang tách phần ghi chú |
| 6 | Ghi chú cuối trang, một đoạn riêng |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu C2 ở 1280 px](mau/mau_1280.png)


**Yêu cầu.** Đánh dấu nội dung theo ý nghĩa, không đổi câu chữ:

- "Nội quy phòng 204": tiêu đề lớn nhất. "Đồ dùng chung", "Khi là người ra khỏi phòng cuối cùng": hai mục lớn.
- Ba món đồ dùng chung: ngang hàng, thứ tự không quan trọng.
- Ba việc khi ra khỏi phòng: làm lần lượt, đảo chỗ là sai.
- Câu cấm cho mượn chìa khóa: một đoạn riêng, là điều không được bỏ qua.
- Dòng họp phòng: ghi chú cuối trang, một đoạn riêng, có đường kẻ ngang phía trên để tách khỏi nội quy.

Tệp phát: `C2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (có phần khung, nội dung chưa có thẻ).

**Đầu ra.** Tệp `index.html` đã đánh dấu. Ví dụ: đọc riêng các tiêu đề ra dàn ý dưới đây; ba việc hiện số 1, 2, 3 do trình duyệt tự đánh.

```text
Nội quy phòng 204
  Đồ dùng chung
  Khi là người ra khỏi phòng cuối cùng
```

**Tự kiểm.** Trong thư mục `C2`, chạy `python kiem_tra.py`.
