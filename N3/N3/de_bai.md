## N3. Trang hướng dẫn của câu lạc bộ cây ban công Lá Mới

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `header`, `nav`, `main`, `article`, `section`, `aside`, `footer`; cây trợ năng (Lesson 03); tiêu đề, danh sách, liên kết (Session 01)

**Bối cảnh.** Câu lạc bộ Lá Mới viết bài hướng dẫn tưới cây cho thành viên mới. Bản trước là một khối chữ: tin đổi cây lẫn giữa bài, người đọc tưởng đó là một bước tưới; cây trợ năng của Chrome không có vùng nào.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N3, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Dựng trang từ `noi_dung.txt`, chọn thẻ theo vai trò từng phần, giữ nguyên câu chữ:

- Đầu trang: tên câu lạc bộ, thanh điều hướng ba liên kết; "Lịch họp" nhảy tới dòng lịch họp.
- Bài hướng dẫn là nội dung chính, trọn ý khi tách riêng, ba mục có tiêu đề.
- Khung đổi cây: bỏ đi thì bài vẫn trọn; đặt ngoài bài hướng dẫn (không nằm trong `article` hay `section`).
- Cuối trang: lịch họp, dòng giới thiệu.

Tệp phát: `N3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (bộ khung, phần thân trống), `starter/noi_dung.txt`.

**Đầu ra.** Tệp `index.html`. Ví dụ đo trên Chrome:

| Đo | Kết quả mong đợi |
|---|---|
| Vùng trong cây trợ năng | 5: banner, navigation, main, complementary, contentinfo (khi khung đổi cây đặt ngoài `article`; đặt trong `article` thì Chrome chỉ đo ra 4 vùng) |
| Bấm "Lịch họp" | Địa chỉ thêm `#lich-hop`; trang dài hơn màn hình thì cuộn tới dòng lịch họp |
| Trình kiểm W3C | Không lỗi, không cảnh báo |

**Tự kiểm.** Trong thư mục `N3`, chạy `python kiem_tra.py`.
