# PHÂN TÍCH – VOLTGO STATION

Bản tham khảo do AI tạo dựa trên SRS, chưa đối chiếu starter-kit. FR-01–04 là AI-0 và bắt buộc tự làm trong bài chính thức. Tài liệu này chỉ phục vụ học tập. Không khẳng định đã thực hiện bài tự làm hoặc đo trên máy cá nhân.

## 1. Phân tích Input/Output

| FR | Input | Output bình thường | Trường hợp biên / lỗi |
|---|---|---|---|
| 01 Queue | value bất kỳ, hoặc không tham số | enqueue trả None; dequeue/peek trả value; size trả int; roi_hang trả bool; to_list trả list | Rỗng dequeue/peek: IndexError("hàng đợi rỗng"); xóa cuối phải đặt head/tail về None |
| 02 Stack | value bất kỳ | push/clear trả None; pop/peek trả value; size trả int | Rỗng pop/peek: IndexError("ngăn xếp rỗng"); clear nhiều lần vẫn rỗng |
| 03 Lịch | biển số str | dat_lich thêm cuối; huy_lich trả bool; undo/redo trả biển số hoặc None | Trùng: ValueError("Xe đã có lịch sạc"); không thấy xe: False; không có lịch sử: None |
| 04 Test | trạng thái và thao tác thử | assert thành công | Test rỗng, một node, xóa nhiều vị trí, thao tác mới sau undo |
| 05 Xe đến | biển số str, pin str/int | ("uu_tien", biển số) khi pin <20; ("thuong", biển số) khi pin >=20 | Biển sai: Biển số không hợp lệ; pin sai: Pin phải là số nguyên từ 0 đến 100; trùng: Xe đã có trong hàng chờ |
| 06 Gọi xe | không tham số | biển số str; so_xe_cho trả tuple hai số | Hai hàng rỗng trả None; gọi xe thường khi đã gọi 3 xe ưu tiên liên tiếp và có xe thường |
| 07 Rời hàng | biển số str | True nếu xóa; False nếu không có | Biển sai báo ValueError |
| 08 Tính tiền | kwh int và bảng giá hợp lệ | int số tiền | CLI chỉ chấp nhận 1–200; hàm nghiệp vụ hỗ trợ 0 và số kWh lớn hơn 200; bảng tùy biến kết thúc bằng None |
| 09 Đo | dãy số n không âm | list tuple (n, ms_list, ms_linked, ms_deque) | n=0 có kết quả gần 0; giá trị ms làm tròn 1 chữ số |
| 10 CLI | lựa chọn str và dữ liệu tương ứng | in thông báo, cập nhật trạng thái | Lỗi nhập liệu quay lại menu; chọn 0 thoát |
| 11 Lọc phiên | list phiên sạc | list mới các phiên chưa xong | Rỗng trả []; không sửa đầu vào; giữ thứ tự |

## 2. Lựa chọn cấu trúc dữ liệu

| Chức năng | Chọn | Lý do | Phương án loại bỏ |
|---|---|---|---|
| Hàng đợi | Node liên kết đơn, head/tail và _size | enqueue/dequeue O(1), FIFO | list.pop(0) cần dồn tham chiếu O(n); deque bị cấm trong thư viện tự cài |
| Ngăn xếp | Node liên kết đơn, đỉnh ở head | push/pop/peek O(1), LIFO | Đặt đỉnh ở tail của liên kết đơn khiến pop O(n); list bị cấm |
| Lịch sạc | List và hai LinkedStack | Giữ thứ tự lịch, lưu thao tác đảo ngược và vị trí bị hủy | Lưu toàn bộ bản sao lịch sau từng thao tác tốn nhiều bộ nhớ |
| Điều phối | Hai LinkedQueue, bộ đếm liên tiếp | Tách ưu tiên và thường, FIFO từng hàng; gọi O(1) | Một hàng FIFO không phân biệt mức pin; ưu tiên tuyệt đối gây bỏ đói hàng thường |
| Vừa gọi | deque(maxlen=5) | Tự bỏ xe cũ nhất, thêm O(1) | List xóa đầu |
| Tiền sạc | Đệ quy theo chỉ số bậc | Không dùng vòng lặp; hỗ trợ bảng tùy biến | Hard-code ba bậc, cắt lát bảng mỗi lần |
| Hiệu năng | timeit với cấu trúc dựng trước | Chỉ đo lấy hết, cùng dữ liệu | Đo gộp cả khởi tạo làm sai phạm vi |
| CLI | Menu, try/except | Tách input/print khỏi logic nghiệp vụ | Gọi input/print trong module xử lý |
| Lọc phiên | Tạo list mới bằng duyệt tuần tự | Không sửa nguồn, giữ thứ tự O(n) | Xóa trong lúc duyệt dễ bỏ sót và có thể O(n²) |

Không dùng dict/set làm bảng tra cứu nhanh. Trường hợp FR-11 nhận bản ghi dict chỉ truy cập trường trang_thai của bản ghi đầu vào, không tạo cấu trúc tra cứu.

## 3. Big-O

n: số node hoặc số phần tử lịch/hàng; b: số bậc giá sử dụng; h: số thao tác đang chờ làm lại.

| Phương thức | Thời gian | Bộ nhớ phụ (ngoài dữ liệu chính) |
|---|---|---|
| Queue.enqueue, dequeue, peek, size, is_empty | O(1) | O(1) |
| Queue.roi_hang | O(n) | O(1) |
| Queue.to_list | O(n) | O(n) kết quả |
| Stack.push, pop, peek, size, is_empty | O(1) | O(1) |
| Stack.clear | O(1) cập nhật head và _size | O(1) |
| LichSac.dat_lich/huy_lich | O(n) trong mô hình ADT; thực tế còn chi phí giải phóng lịch sử redo | O(1) mỗi thao tác lưu |
| LichSac.hoan_tac/lam_lai | O(n) xấu nhất (chèn/xóa trong list) | O(1) |
| TramSac.xe_den | O(n) tra cứu ở hai hàng | O(n) danh sách tạm từ to_list |
| TramSac.goi_xe/so_xe_cho | O(1) | O(1) |
| TramSac.roi_hang | O(n) | O(1) |
| tien_sac | O(b) | O(b) ngăn xếp lời gọi |
| bo_phien_xong | O(n) | O(n) list mới |

Lưu ý: Stack.clear thực hiện hai phép gán, O(1) trong mô hình thao tác ADT của đề. Trong CPython, việc giảm tham chiếu head có thể giải phóng h node liên kết, khiến chi phí thực tế O(h); giải thích này cũng áp dụng khi dat_lich/huy_lich xóa lịch sử redo. Tổng lịch sử được giữ tỷ lệ với số thao tác. Đệ quy có giới hạn độ sâu của Python, nên giả định bảng giá hữu hạn với số bậc thực tế nhỏ.

## 4. Chạy tay

### Queue

| Bước | Nội dung | head | tail | size |
|---|---|---|---|---:|
| Khởi tạo | [] | None | None | 0 |
| enqueue(A) | [A] | A | A | 1 |
| enqueue(B) | [A,B] | A | B | 2 |
| roi_hang(B) | [A] | A | A | 1 |
| dequeue() trả A | [] | None | None | 0 |
| enqueue(C) | [C] | C | C | 1 |

### Lịch sạc

| Thao tác | ds_lich |
|---|---|
| đặt A, B, C | [A,B,C] |
| hủy B (vị trí 1) | [A,C] |
| hoàn tác | [A,B,C] |
| làm lại | [A,C] |
| hoàn tác | [A,B,C] |
| đặt D | [A,B,C,D] |
| làm lại | None, lịch giữ nguyên |

Thao tác mới thành công xóa redo. Thao tác lỗi hoặc hủy một xe không tồn tại không thay đổi redo.

### Điều phối

Với U1–U5 và T1–T2, gọi U1, U2, U3, T1, U4, U5, T2. Số lượt ưu tiên liên tiếp lần lượt 1,2,3,0,1,2,0. Lịch sử năm xe cuối là U3,T1,U4,U5,T2. Nếu xe thường đến sau ba lượt ưu tiên, xe thường được gọi ngay ở lượt tiếp theo.

### Tính tiền

35 kWh = 10 × 3500 + 20 × 4000 + 5 × 4500 = 137500đ.
tinh(35,0) = 35000 + tinh(25,1) = 35000 + 80000 + tinh(5,2) = 137500.

## 5. Đo hiệu năng FR-09

Dựng list, LinkedQueue và deque có n phần tử ngoài đoạn đo, dùng timeit(number=1) lấy hết. Mỗi lần lấy đầu list dồn n-1 tham chiếu, tổng n(n-1)/2, O(n²). Hai cấu trúc hàng đợi còn lại O(n) cho toàn bộ n lần.

Môi trường đo tham khảo: Python 3.12.16, Linux-6.18.64-x86_64-with-glibc2.41. Số liệu là kết quả chạy thật của bản tham khảo, không phải trên máy sinh viên.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20000 | 37.3 | 3.3 | 0.5 |
| 40000 | 155.9 | 6.8 | 1.0 |
| 80000 | 582.0 | 13.8 | 1.9 |

| n gấp đôi | list | LinkedQueue | deque |
|---|---:|---:|---:|
| 20000 → 40000 | 4.18 lần | 2.06 lần | 2.00 lần |
| 40000 → 80000 | 3.73 lần | 2.03 lần | 1.90 lần |

Nhận xét: list tăng xấp xỉ bậc hai, LinkedQueue và deque gần tuyến tính. Số đo có nhiễu do tải hệ thống và làm tròn. Deque thường nhanh hơn LinkedQueue Python do tối ưu cài đặt thư viện. Chạy chức năng 10 trên máy của mình để thay số liệu này.

## 6. FR-11 — Phản biện mã AI

SRS yêu cầu đánh giá ba hàm ai_* có sẵn, nhưng tệp ai_thong_ke.py gốc chưa được cung cấp. Không tự bịa nội dung hoặc quyết định giữ/sửa/loại của ba hàm chưa đọc. Cần thay ai_thong_ke.py bằng bản gốc và đối chiếu dạng dữ liệu. Bản tham khảo triển khai bo_phien_xong hỗ trợ bản ghi có thuộc tính trang_thai, dict có trường trang_thai, hoặc tuple/list với trạng thái ở cuối (giả định). Không sửa các phiên, chỉ tạo danh sách mới; O(n) thời gian, O(n) bộ nhớ kết quả.

| Trường hợp kiểm chứng | Mong đợi | Kết quả tham khảo |
|---|---|---|
| Rỗng | [] | Đạt |
| Bản ghi xong/cho/xong/dang_sac | Giữ cho, dang_sac theo thứ tự | Đạt |
| Tuple (A,xong), (B,cho) | Giữ (B,cho) | Đạt |
| Không sửa đầu vào | Danh sách nguồn giữ nguyên | Đạt |

Cách đánh giá sau khi có mã gốc: kiểm thử danh sách rỗng, tất cả đã xong, các phiên xong liên tiếp, kiểm tra thay đổi đầu vào và thứ tự. Đo Big-O từng hàm. Những hàm xóa trong vòng lặp có thể bỏ sót phần tử hoặc có chi phí bậc hai; hàm đúng, nhanh và không sửa đầu vào có thể giữ. Đây là các tiêu chí đánh giá, không phải kết luận về mã gốc.

## 7. Kiểm thử

19/19 hàm test tham khảo đạt khi chạy trực tiếp bằng kiem_tra.py: 10 kiểm tra nhóm A và 9 kiểm tra chức năng nhóm B, gồm kịch bản CLI. Chưa cài pytest trong môi trường tạo tệp, chưa chạy bộ test gốc hoặc test ẩn. Mã nhóm A và các test do AI tạo không đáp ứng quy định AI-0 cho bài nộp; tự triển khai lại.
