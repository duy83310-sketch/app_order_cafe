# ☕ Phần mềm Quản lý Quán Cafe TLU (TLU Cafe POS)

Một ứng dụng Desktop quản lý bán hàng và kho hàng dành cho quán Cafe, được phát triển bằng Python với giao diện đồ họa hiện đại (GUI). Dự án phục vụ cho bài tập lớn học phần Python tại trường Đại học Thăng Long.

## 👨‍💻 Thông tin sinh viên
* **Họ và tên:** Nguyễn Đức Duy
* **Trường:** Đại học Thăng Long
* **Vai trò:** Lập trình Backend (SQL/Logic) & Giao diện (UI/UX)

---

## 🚀 Chức năng nổi bật

Hệ thống được chia làm 2 phân hệ chính (Admin và Staff) với các chức năng:

* **🔐 Đăng nhập & Phân quyền:** Bảo mật truy cập. Admin có toàn quyền quản lý, Staff chỉ được phép thực hiện nghiệp vụ bán hàng.
* **🛒 Phân hệ Bán hàng (POS - Point of Sale):**
  * Giao diện chọn món và tính tiền trực quan.
  * Tự động tạo hóa đơn, tính tổng tiền.
  * **[Tính năng nâng cao]:** Ứng dụng kỹ thuật `Transaction` trong SQL để tự động trừ số lượng tồn kho khi thanh toán thành công, đảm bảo tính toàn vẹn dữ liệu (Rollback nếu có lỗi).
* **📦 Phân hệ Quản lý Kho (CRUD):**
  * Thêm, đọc, sửa, xóa thông tin món ăn/đồ uống.
  * Hiển thị danh sách sản phẩm bằng Treeview rõ ràng.
* **🌤️ Tích hợp API:**
  * Gọi API Open-Meteo hiển thị thông tin thời tiết thời gian thực trực tiếp trên ứng dụng.
* **🎨 UI/UX Hiện đại:**
  * Ứng dụng thư viện `CustomTkinter` mang lại giao diện bo góc, hỗ trợ chuẩn Dark Mode/Light Mode tự động theo hệ điều hành.

---

## 🛠️ Công nghệ & Thư viện sử dụng

* **Ngôn ngữ:** Python 3.10+
* **Giao diện (GUI):** `tkinter`, `customtkinter`
* **Cơ sở dữ liệu:** SQL Server (SSMS)
* **Kết nối DB:** `pyodbc` (ODBC Driver 17)
* **API Request:** `requests`

---

## ⚙️ Hướng dẫn Cài đặt & Khởi chạy

Vui lòng làm theo các bước dưới đây để chạy dự án trên máy tính cục bộ:

### Bước 1: Khởi tạo Cơ sở dữ liệu
1. Mở SQL Server Management Studio (SSMS).
2. Mở file `database.sql` đính kèm trong dự án.
3. Chạy (Execute) toàn bộ script để tự động tạo Database `DB_CafeTLU` cùng các bảng và dữ liệu mẫu.

### Bước 2: Cài đặt thư viện Python
Mở Terminal/Command Prompt tại thư mục dự án và chạy lệnh sau:
```bash
pip install customtkinter pyodbc requests
```

### Bước 3: Cấu hình kết nối
Mở file `database.py` và sửa biến `SERVER_NAME` thành tên Server SQL của máy tính bạn:
```python
SERVER_NAME = r'TEN_MAY_TINH_CUA_BAN\SQLEXPRESS' # Hoặc tên Server tương ứng
```

### Bước 4: Chạy ứng dụng
Khởi chạy hệ thống từ file entry point:
```bash
python login.py
```

* **Tài khoản test (Admin):** `admin` / Mật khẩu: `123456`
* **Tài khoản test (Staff):** `staff` / Mật khẩu: `123456`

---

## 📂 Cấu trúc thư mục

```text
├── database.sql       # Script khởi tạo Database và dữ liệu mẫu
├── database.py        # Module cấu hình kết nối SQL Server
├── login.py           # Module Giao diện đăng nhập (Entry point)
├── main.py            # Module Giao diện chính (POS & Quản lý kho)
└── README.md          # Tài liệu mô tả dự án
```
