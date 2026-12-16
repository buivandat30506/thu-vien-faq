# Hỏi đáp thư viện bằng tiếng Việt

Tra cứu câu trả lời trong 15 mục hỏi đáp của một thư viện giả định. Dữ liệu được lưu trong [faq.json](faq.json). Các thông tin về giờ giấc, phí và nội quy chỉ dùng để minh họa.

Thử `dat phong hoc nhom`, `gia han sach` và `Hôm nay có mưa không?` để so sánh câu có kết quả với câu bị từ chối.

## Chạy trên máy

Dùng Python 3.12. Mở PowerShell trong thư mục chứa `app.py` rồi chạy:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Mở [http://127.0.0.1:8012](http://127.0.0.1:8012) trên trình duyệt. Nhấn Ctrl+C để dừng. Trên macOS hoặc Linux, thay `.\.venv\Scripts\python.exe` bằng `.venv/bin/python`.

Để chạy kiểm thử và xem lại kết quả:

```powershell
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe evaluate.py
```

## Cách tìm câu trả lời

- [search.py](search.py) lọc từ đệm, chuyển câu hỏi về chữ thường, bỏ dấu tiếng Việt, đổi “đ” thành “d” và chuẩn hóa khoảng trắng.
- TF-IDF biểu diễn mỗi câu hỏi mẫu bằng các cụm 3–5 ký tự trong từng từ. Cách này giúp khớp cả các từ viết không dấu.
- Tính độ tương đồng cosine với 15 câu hỏi và 15 cách viết khác. Nếu điểm cao nhất dưới 0,35 hoặc không quá một nửa số từ khác nhau của truy vấn xuất hiện trong mẫu tốt nhất, ứng dụng yêu cầu thêm từ khóa. Nếu đủ điểm, ứng dụng hiển thị câu hỏi gốc kèm câu trả lời đã viết sẵn.
- Để thêm nội dung, thêm một bản ghi gồm `id`, `question`, `alias`, `answer` vào tệp JSON rồi khởi động lại ứng dụng.

## Đánh giá

[evaluate.py](evaluate.py) dùng [55 truy vấn viết tay](queries.csv), gồm 3 cách hỏi cho mỗi mục và 10 câu ngoài chủ đề. Các ví dụ này đã được dùng để cải tiến bộ lọc và cách viết khác của câu hỏi. [20 câu bổ sung](extra.csv) được đánh giá riêng sau khi chốt cách tìm kiếm. Câu bị từ chối khi có đáp án cũng tính là sai.

| Bộ ví dụ | Đúng khi có đáp án | Từ chối đúng khi ngoài chủ đề |
|---|---:|---:|
| 55 câu phát triển | 36/45 | 10/10 |
| 20 câu bổ sung | 12/15 | 5/5 |

Ví dụ, “In A4 bao nhiêu tiền” bị từ chối dù liên quan đến mục in tài liệu. Đây là một hạn chế của quy tắc kiểm tra số từ trùng.

Kết quả chỉ phản ánh bộ ví dụ nhỏ này. Từ đồng nghĩa ít trùng ký tự có thể bị bỏ sót. Câu ngoài phạm vi nhưng trùng từ khóa cũng có thể được chấp nhận. Chạy `evaluate.py` để xem từng trường hợp sai và điểm tương đồng.

Dự án học tập được xây dựng với sự hỗ trợ của AI.
