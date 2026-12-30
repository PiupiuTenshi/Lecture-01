# Chương 01 — Client-Server Form-Validation Split Layout

- **Trường** — Học viện Công nghệ Bưu chính Viễn thông - Phân viện Thành phố Hồ Chí Minh
- **Khoa** — Công nghệ Thông tin 2
- **Học phần** — INT1405 Hệ thống Phân tán
- **Sinh viên** — Phạm Minh Sáng (N23DCCN051)
- **Email trường** — n23dccn051@student.ptithcm.edu.vn

## Đề bài

Thiết kế kiến trúc client–server cho biểu mẫu đăng ký trên web (JavaScript + HTTP). Đưa việc kiểm tra đầu vào đơn giản xuống trình duyệt để phản hồi ngay khi dữ liệu sai và tránh một lượt khứ hồi qua mạng WAN. So sánh hai luồng với cùng quy tắc và độ trễ mô phỏng 2 giây mỗi yêu cầu.

1. **Task 1 — Kiểm tra tại server.** Biểu mẫu luôn gửi yêu cầu HTTP. Server kiểm tra và trình duyệt hiển thị kết quả cùng thời gian chờ.
2. **Task 2 — Kiểm tra tại client và server.** Trình duyệt báo lỗi tại chỗ nếu tên người dùng dưới 5 ký tự hoặc mật khẩu dưới 8 ký tự. Dữ liệu qua bước này được gửi đến server để kiểm tra lại.

## Kiến trúc và phân chia giao diện

```mermaid
flowchart LR
    A[Task 1: Biểu mẫu] -->|Mọi lần gửi| HTTP["POST /register"]
    B[Task 2: Biểu mẫu] --> C{Kiểm tra trong JavaScript}
    C -->|Sai| D[Hiển thị lỗi ngay]
    C -->|Hợp lệ| HTTP
    HTTP -->|WAN mô phỏng 2 giây| S[Flask kiểm tra JSON, kiểu và độ dài]
    S --> R[Trả mã HTTP và kết quả JSON]
    R --> U[Trình duyệt hiển thị kết quả và thời gian chờ]
```

- **Client** đọc giá trị biểu mẫu, hiển thị trạng thái và đo thời gian phản hồi. Task 2 đếm số điểm mã Unicode để đồng nhất với cách Python đếm ký tự.
- **Server** quyết định dữ liệu có hợp lệ hay không. `POST /register` nhận đối tượng JSON chứa hai chuỗi `username` và `password`, rồi trả `status` và `message`. Mã `200` báo dữ liệu hợp lệ, `400` báo JSON sai hoặc trường không đạt quy tắc, `413` báo payload vượt 4096 byte và `415` báo sai kiểu nội dung.
- **Giấu độ trễ.** Với dữ liệu sai, Task 1 tốn một lượt HTTP còn Task 2 phản hồi tại trình duyệt và phát sinh 0 yêu cầu đăng ký. Dữ liệu hợp lệ vẫn cần một lượt HTTP để server xác nhận. Khoảng chờ 2 giây được mô phỏng bằng `sleep` tại server để dễ so sánh trên cùng một máy.
- **Kiểm tra độc lập.** Server kiểm tra lại cả kiểu và độ dài vì có thể nhận yêu cầu từ bên ngoài biểu mẫu. Bản mô phỏng chỉ kiểm tra dữ liệu và không tạo tài khoản hay lưu mật khẩu.

## Cài đặt và chạy

Cần Python 3.9 trở lên và trình duyệt hỗ trợ JavaScript. Chạy các lệnh sau trong PowerShell tại thư mục chứa `server.py`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe server.py
```

Trên macOS hoặc Linux, dùng `python3 -m venv .venv` rồi dùng `.venv/bin/python` thay cho đường dẫn Python của Windows.

Mở [Task 1](http://127.0.0.1:5000/client_task1.html) và [Task 2](http://127.0.0.1:5000/client_task2.html). Nhập dữ liệu mẫu và bấm **Đăng Ký**. Có thể xem các yêu cầu `POST /register` trong tab **Network** của công cụ phát triển trình duyệt.

## Dữ liệu mẫu

| Tên người dùng | Mật khẩu mẫu | Kết quả |
| --- | --- | --- |
| `abc` | `demo2026` | Task 1 nhận HTTP 400 sau khoảng 2 giây. Task 2 báo lỗi tên tại chỗ. |
| `student01` | `123` | Task 1 nhận HTTP 400 sau khoảng 2 giây. Task 2 báo lỗi mật khẩu tại chỗ. |
| `student01` | `demo2026` | Cả hai task nhận HTTP 200 sau khoảng 2 giây. |

## Ảnh chụp khi chạy

**Task 1 — Tên quá ngắn, lỗi trả về từ server**

![Task 1 báo lỗi tên người dùng sau độ trễ mô phỏng](images/task1-server-error.png)

**Task 2 — Cùng dữ liệu, lỗi hiển thị ở trình duyệt**

![Task 2 báo lỗi tên người dùng tức thì](images/task2-client-error.png)

**Task 2 — Dữ liệu hợp lệ, kết quả trả về từ server**

![Task 2 nhận kết quả hợp lệ sau độ trễ mô phỏng](images/task2-success.png)
