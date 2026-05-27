import tkinter as tk
from tkinter import messagebox
import database
import main # Module chính (sẽ tạo ở Bước 4)

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Đăng nhập - Quản lý Cafe TLU")
        self.root.geometry("400x250")
        self.root.eval('tk::PlaceWindow . center') # Lệnh căn giữa cửa sổ trên màn hình
        
        # --- TIÊU ĐỀ ---
        lbl_title = tk.Label(root, text="HỆ THỐNG QUẢN LÝ QUÁN CAFE TLU", font=("Arial", 14, "bold"), fg="blue")
        lbl_title.pack(pady=20)
        
        # --- FORM NHẬP TÀI KHOẢN / MẬT KHẨU ---
        frame_form = tk.Frame(root)
        frame_form.pack()
        
        lbl_user = tk.Label(frame_form, text="Tài khoản:", font=("Arial", 12))
        lbl_user.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.txt_user = tk.Entry(frame_form, font=("Arial", 12))
        self.txt_user.grid(row=0, column=1, padx=10, pady=10)
        
        lbl_pass = tk.Label(frame_form, text="Mật khẩu:", font=("Arial", 12))
        lbl_pass.grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.txt_pass = tk.Entry(frame_form, font=("Arial", 12), show="*") # show="*" để ẩn mật khẩu
        self.txt_pass.grid(row=1, column=1, padx=10, pady=10)
        
        # --- NÚT ĐĂNG NHẬP ---
        btn_login = tk.Button(root, text="Đăng nhập", font=("Arial", 12, "bold"), bg="green", fg="white", width=15, command=self.login)
        btn_login.pack(pady=20)
        
    def login(self):
        """Xử lý sự kiện khi bấm nút Đăng nhập"""
        username = self.txt_user.get()
        password = self.txt_pass.get()
        
        # Kiểm tra dữ liệu rỗng
        if not username or not password:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ tài khoản và mật khẩu!")
            return
            
        # Kết nối tới Database
        conn = database.get_connection()
        if not conn:
            messagebox.showerror("Lỗi", "Không thể kết nối đến SQL Server!")
            return
            
        try:
            cursor = conn.cursor()
            # Truy vấn kiểm tra đăng nhập. Dùng ? để tránh lỗi SQL Injection
            query = "SELECT Role FROM Users WHERE Username=? AND Password=?"
            cursor.execute(query, (username, password))
            row = cursor.fetchone() # Lấy 1 dòng kết quả
            
            if row:
                role = row[0] # Lấy quyền của người dùng (Admin hoặc Staff)
                messagebox.showinfo("Thành công", f"Đăng nhập thành công!\nQuyền: {role}")
                self.root.destroy() # Đóng cửa sổ đăng nhập
                
                # Mở cửa sổ chính và truyền quyền (role) qua
                main_window = tk.Tk()
                app = main.MainWindow(main_window, role)
                main_window.mainloop()
            else:
                messagebox.showerror("Lỗi", "Tài khoản hoặc mật khẩu không đúng!")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {e}")
        finally:
            if conn:
                conn.close()

# Đoạn code để chạy độc lập file login.py
if __name__ == "__main__":
    root = tk.Tk()
    app = LoginWindow(root)
    root.mainloop()
