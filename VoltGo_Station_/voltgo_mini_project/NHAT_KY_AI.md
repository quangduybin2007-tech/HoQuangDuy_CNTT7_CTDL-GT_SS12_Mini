# NHẬT KÝ AI – VoltGo Station

Ngày tạo bản tham khảo: 16/12/2026.

- Liên kết cuộc trò chuyện: sinh viên dán liên kết chia sẻ thực tế của cuộc trò chuyện này.
- Yêu cầu: triển khai bản tham khảo độc lập theo SRS, có code ở các tệp, không có comment, đóng gói ZIP.
- AI đã viết mã nhóm A (FR-01–04) để học, không phải mã sinh viên tự thực hiện. Không sử dụng bản này để khai báo AI-0.
- AI đã viết mã nhóm B FR-05–10 và hàm bo_phien_xong FR-11. Chưa có starter-kit, nên một số tên thuộc tính, các hàm có sẵn, và cách đọc trạng thái phiên là giả định.
- Test_cong_khai.py trong gói là bản tham khảo độc lập, không phải test chính thức. Chạy 19/19 hàm test trực tiếp thành công; chưa chạy pytest.
- Số liệu hiệu năng được đo thật trong môi trường AI, chưa đo trên máy sinh viên.
- Yêu cầu của người dùng không dùng comment trong mã, khác NFR-03 của đề yêu cầu chú thích.

## FR-11 – bảng phản biện

Chưa có ba hàm ai_* của starter-kit, nên chưa thể kết luận thay cho mã gốc.

| Hàm gốc | Giữ / sửa / loại bỏ | Lý do | Dữ liệu thử | Kết quả thật |
|---|---|---|---|---|
| Hàm ai_* thứ nhất (chưa có mã) | Chưa đánh giá | Thiếu tệp nguồn | Sinh viên bổ sung | Chưa chạy |
| Hàm ai_* thứ hai (chưa có mã) | Chưa đánh giá | Thiếu tệp nguồn | Sinh viên bổ sung | Chưa chạy |
| Hàm ai_* thứ ba (chưa có mã) | Chưa đánh giá | Thiếu tệp nguồn | Sinh viên bổ sung | Chưa chạy |

## Các trường hợp biên đã kiểm chứng

- Xe có pin 19% vào hàng ưu tiên, 20% vào hàng thường.
- Xe thường đến sau khi đã gọi 3 xe ưu tiên vẫn được phục vụ ở lượt kế tiếp.
- Không chấp nhận biển sai, pin lẻ, pin ngoài khoảng, xe trùng; trạng thái không bị thay đổi.
- Tính tiền ở các mốc 10, 11, 30, 31, 35, 200 và bảng giá tùy chỉnh.
- Lọc phiên xong liên tiếp, giữ thứ tự và không sửa danh sách đầu vào.

Sau khi có starter-kit, ghi lại tên hàm thật, lỗi tìm được, quyết định giữ/sửa/loại, và kết quả kiểm chứng trên máy cá nhân. Không khai báo đã chạy trường hợp chưa thực hiện.
