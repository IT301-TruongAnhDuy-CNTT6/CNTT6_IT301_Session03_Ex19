# PHÂN TÍCH BÀI TẬP 19 – ĐỆ QUY

## 1. Đầu vào và đầu ra
- `category_total(category)`: nhận tuple `(name, items)`, trả về tổng các khoản tiền và tổng của mọi danh mục con.
- `report_lines(category, level=0)`: trả về danh sách dòng báo cáo, mỗi cấp thụt thêm hai dấu cách.
- `find_path(category, name)`: trả về đường dẫn từ gốc đến danh mục đầu tiên trùng tên; không tìm thấy thì trả `None`.
- `category_report(category)`: ghép các dòng báo cáo thành một chuỗi.
Khoản hoàn tiền là số âm nên được cộng trực tiếp vào tổng.

## 2. Trường hợp biên
1. Danh mục rỗng: tổng bằng 0.
2. Khoản hoàn tiền âm: làm giảm tổng.
3. Tên khác hoa/thường hoặc có khoảng trắng thừa: chuẩn hóa trước khi so sánh.
4. Tên trùng: chọn kết quả đầu tiên theo thứ tự duyệt.
5. Không tìm thấy tên: trả về `None`.
6. Cây sâu 300 cấp: được kiểm tra trong `kiem_tra.py`.

## 3. Ôn tập Lesson 01
**Câu 1 – Thành phần của đệ quy:** điều kiện dừng, lời gọi đệ quy với bài toán nhỏ hơn và bước kết hợp kết quả.

**Câu 2 – Thiếu điều kiện dừng:** hàm gọi lặp không kết thúc cho đến khi vượt giới hạn ngăn xếp, gây `RecursionError`.

**Câu 3 – Khi dùng đệ quy:** phù hợp với cấu trúc tự lặp như cây thư mục, cây danh mục hoặc bài toán chia thành các bài toán con cùng dạng.

## 4. Độ sâu ngăn xếp lời gọi
Với độ sâu lớn nhất D, độ sâu lời gọi là O(D). Bộ kiểm thử tạo cây sâu 300 cấp. Độ sâu này nằm dưới giới hạn đệ quy mặc định thông thường của Python. Nếu dữ liệu có thể sâu hơn, nên cân nhắc duyệt bằng stack tường minh.

## 5. Cây danh mục và thứ tự `report_lines`
Cây có nút gốc; mỗi phần tử trong `items` là khoản tiền hoặc danh mục con. Hàm duyệt tiền thứ tự (pre-order): tạo dòng của nút hiện tại trước, sau đó duyệt lần lượt các danh mục con với `level + 1`. Vì vậy cha luôn xuất hiện trước con và thứ tự ban đầu được giữ nguyên.

## 6. Truyền kết quả trong `find_path`
Nếu tên nút hiện tại khớp, hàm trả về tên đó. Nếu không, hàm tìm lần lượt trong từng nhánh. Khi nhánh con trả về kết quả khác `None`, nút cha thêm tên của mình vào đầu đường dẫn và truyền kết quả lên trên. Nếu mọi nhánh đều không tìm thấy, trả `None`.

## 7. Độ phức tạp
Gọi N là tổng số nút và khoản tiền, D là độ sâu lớn nhất:
- `category_total`: O(N) thời gian, O(D) ngăn xếp.
- `find_path`: O(N) thời gian trường hợp xấu nhất, O(D) ngăn xếp.
- `report_lines`: do gọi `category_total` riêng tại từng nút, cây dạng chuỗi sâu có thể tốn O(N²); danh sách kết quả chiếm O(N).
- `category_report`: thêm O(N) để ghép các dòng.

**Tối ưu:** có thể duyệt hậu thứ tự, tính tổng mỗi nút đúng một lần rồi lưu lại trước khi tạo báo cáo. Khi đó thời gian có thể giảm về O(N), đổi lại cần O(N) bộ nhớ phụ. Bản hiện tại giữ cách viết trực tiếp để dễ theo dõi.
