# VoltGo Station — IT301 Mini Project 01

Bản triển khai tham khảo bằng Python 3.10+, dựa trên SRS được cung cấp. Tất cả tệp Python đều có code và không có comment.

**Lưu ý về AI:** Đây là mã do AI tạo, bao gồm cả phần FR-01–04 để phục vụ việc học. Đề quy định FR-01–04 phải tự làm (AI-0), vì vậy không nộp nguyên phần này với tư cách mã tự viết. Nhật ký ghi đúng nguồn mã. Chưa có starter-kit của giảng viên nên chưa thể xác nhận tên thuộc tính, thân hàm có sẵn hoặc kết quả test chính thức. Tệp test_cong_khai.py trong gói là test tham khảo do AI viết, không phải test của giảng viên. FR-11 thiếu ba hàm ai_* gốc để phản biện.

## Cấu trúc

    voltgo_mini_project/
        voltgo_station/
            ctdl.py
            lich_sac.py
            test_cua_toi.py
            tram_sac.py
            tien_sac.py
            do_hieu_nang.py
            main.py
            ai_thong_ke.py
            test_cong_khai.py
            kiem_tra.py
        PHAN_TICH.md
        NHAT_KY_AI.md
        README.md
        requirements.txt
        .gitignore

## Chạy chương trình

Giải nén, mở thư mục voltgo_mini_project bằng VSCode, mở Terminal:

    cd voltgo_station
    python main.py

Chọn từ 0 đến 10, dùng biển số như 51K-123.45. Chọn 10 để đo thời gian thật trên máy cá nhân.

## Kiểm tra

Chạy kiểm tra độc lập, không cần cài thư viện:

    python kiem_tra.py

Kết quả trong môi trường tạo bản tham khảo: 19/19 kiểm tra đạt, gồm kịch bản CLI dài có nhập sai và đo hiệu năng.

Để chạy bằng pytest:

    python -m pip install -r ../requirements.txt
    python -m pytest -q

Môi trường hiện tại chưa cài pytest nên đã chạy trực tiếp 19 hàm test bằng kiem_tra.py; không khẳng định đã chạy pytest hay test chính thức.

## Tích hợp với starter-kit

Khi có ZIP khởi đầu, đối chiếu tên lớp, thuộc tính, chữ ký hàm và các hàm có sẵn. Chỉ điền vùng HOAN_THIEN trên tệp chính thức. Tự viết phần AI-0, thay test_cong_khai.py bằng bản của giảng viên và thực hiện phản biện FR-11 với ba hàm AI thực tế. Chạy lại, bổ sung số đo cá nhân và link nhật ký thật. Tạo kho [Tên Lớp]_IT301_MiniProject01. Không đưa cache vào kho.

Mã không chứa comment theo yêu cầu hiện tại của người dùng, dù SRS NFR-03 yêu cầu chú thích; bản nộp cần tuân thủ quy định của giảng viên.
