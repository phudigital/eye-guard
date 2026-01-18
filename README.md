# EyeGuard 👁️ - Ứng dụng Bảo vệ mắt & Pomodoro Timer

**EyeGuard** là một ứng dụng nhỏ gọn trên macOS giúp bạn duy trì sức khỏe đôi mắt và tăng cường sự tập trung bằng phương pháp Pomodoro. Ứng dụng chạy trên thanh menu (menu bar) và tự động nhắc nhở bạn nghỉ ngơi định kỳ thông qua màn hình khóa tạm thời.

## ✨ Tính năng chính

*   **🍅 Pomodoro Timer:** Tự động quản lý chu kỳ Làm việc - Nghỉ ngắn - Nghỉ dài.
*   **🖥️ Màn hình nghỉ ngơi:** Khi đến giờ nghỉ, màn hình sẽ chuyển sang màu đen với đồng hồ đếm ngược, giúp bạn thực sự rời mắt khỏi công việc.
*   **⚙️ Tùy chỉnh linh hoạt:** Cài đặt thời gian làm việc, thời gian nghỉ, và tần suất nghỉ dài theo ý muốn.
*   **🔊 Âm thanh:** Phát âm thanh thông báo nhẹ nhàng khi hết giờ.
*   **🚀 Khởi động cùng macOS:** Tùy chọn tự động chạy ứng dụng khi bạn đăng nhập máy tính.
*   **Menu Bar:** Hiển thị thời gian đếm ngược trực tiếp trên thanh trạng thái.

## 🛠️ Yêu cầu hệ thống

*   Hệ điều hành: **macOS** (do sử dụng thư viện đặc thù của Mac).
*   Python 3 (Đã được tích hợp sẵn trong thư mục `venv`).

## 🚀 Hướng dẫn sử dụng

### 1. Khởi động ứng dụng
Trong thư mục chứa chương trình, tìm và chạy file:
👉 **`start_eye_guard.command`**

*   Một biểu tượng (ví dụ: 🍅) sẽ xuất hiện trên thanh menu bar của bạn kèm theo thời gian đếm ngược.
*   *Lưu ý: Lần đầu chạy, nếu macOS hỏi quyền, hãy chọn "Open" (Mở).*

### 2. Cách hoạt động
*   **Trạng thái Làm việc (Work):** Biểu tượng 🍅. Đồng hồ đếm ngược thời gian làm việc.
*   **Hết giờ làm việc:** Ứng dụng sẽ tự động chuyển sang chế độ nghỉ.
*   **Chế độ Nghỉ (Break):**
    *   Màn hình sẽ bị che phủ bởi một giao diện màu đen (Overlay) để nhắc bạn nghỉ ngơi.
    *   Nhấn phím **`ESC`** nếu bạn cần thoát màn hình nghỉ khẩn cấp.
    *   Sau khi hết giờ nghỉ, ứng dụng tự động chuyển lại trạng thái làm việc.

### 3. Các chức năng trên Menu
Nhấn chuột vào biểu tượng trên thanh menu để mở các tùy chọn:
*   **Nghỉ ngơi ngay (Ngắn):** Bắt buộc kích hoạt chế độ nghỉ ngắn ngay lập tức (dành cho khi bạn mỏi mắt sớm).
*   **Nghỉ ngơi ngay (Dài):** Kích hoạt chế độ nghỉ dài.
*   **Cài đặt:** Mở bảng cấu hình.
*   **Quit EyeGuard:** Thoát hoàn toàn ứng dụng.

### 4. Cấu hình (Cài đặt)
Trong bảng Cài đặt, bạn có thể chỉnh:
*   **Thời gian làm việc:** Mặc định 25 phút.
*   **Nghỉ ngắn:** Mặc định 5 phút.
*   **Nghỉ dài:** Mặc định 15 phút.
*   **Số phiên làm trước khi nghỉ dài:** Mặc định sau 4 phiên làm việc (Pomodoro) sẽ có 1 lần nghỉ dài.
*   **Âm thanh:** Bật/tắt tiếng chuông.
*   **Khởi động cùng máy tính:** Nếu bật, ứng dụng sẽ tự chạy mỗi khi bạn mở máy.

### 5. Tắt ứng dụng
Để tắt hoàn toàn ứng dụng (kể cả tiến trình chạy ngầm), chạy file:
👉 **`stop_eye_guard.command`**

---

## ❓ Khắc phục sự cố

**Không chạy được file .command?**
Nếu bạn click đúp vào file `.command` mà không có gì xảy ra hoặc báo lỗi quyền truy cập, hãy mở Terminal và chạy lệnh sau để cấp quyền thực thi:

```bash
chmod +x start_eye_guard.command stop_eye_guard.command
```

**Màn hình đen không tắt?**
Nhấn phím `ESC` trên bàn phím để thoát ngay lập tức.
