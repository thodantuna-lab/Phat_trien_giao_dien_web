# Bài N3

- **Phần đầu trang:** `position: sticky`; điểm tựa là mép trên của khung nhìn, đặt bằng `top: 0`.
- **Nhãn Món mới:** `position: absolute`; điểm tựa là `.menu-item` có `position: relative`. Nhãn cách viền trên và viền phải `0.75rem`, với `margin: 0`.
- **Nút Gọi đặt bàn:** `position: fixed`; điểm tựa là khung nhìn (viewport), cách mép phải và mép dưới `1rem`.
- **Chân trang:** `padding-bottom: 5rem` để dòng địa chỉ còn đủ khoảng trống phía trên nút khi cuộn hết trang.

Giải thích: nếu bỏ `z-index` của nút thì dù nút có `position: fixed`, nó vẫn có thể bị các thẻ món vẽ đè lên. Mỗi thẻ món cũng là phần tử được định vị (`position: relative`) và đứng sau nút trong HTML. Khi các phần tử có cùng mức z-index, phần tử đứng sau trong thứ tự cây DOM sẽ được vẽ đè lên phần tử đứng trước. Do đó, nút đứng trước `main` trong mã không đủ để đảm bảo nó luôn nằm trên nội dung. `z-index: 20` đặt nút lên lớp cao hơn các thẻ món.
