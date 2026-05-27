import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox
import database

# Cấu hình giao diện CustomTkinter
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class MainWindow(ctk.CTk):
    def __init__(self, role, username="admin"):
        super().__init__()
        self.role = role
        self.username = username
        
        self.title(f"Phần mềm Quản lý Quán Cafe TLU - Quyền: {self.role}")
        self.geometry("1050x700")
        
        # Biến lưu trữ giỏ hàng tạm thời cho chức năng POS
        self.cart = [] 
        self.total_amount = 0
        
        # Tiêu đề chính
        self.lbl_title = ctk.CTkLabel(self, text="HỆ THỐNG QUẢN LÝ QUÁN CAFE", font=ctk.CTkFont(size=24, weight="bold"))
        self.lbl_title.pack(pady=10)

        # =========================================================
        # HỆ THỐNG TAB
        # =========================================================
        self.tabview = ctk.CTkTabview(self, width=1000, height=600)
        self.tabview.pack(padx=20, pady=10, fill="both", expand=True)

        self.tab_pos = self.tabview.add("Bán Hàng (POS)")
        self.tab_manage = self.tabview.add("Quản Lý Kho")

        # Khởi tạo giao diện
        self.setup_pos_tab()
        self.setup_manage_tab()

        # Phân quyền
        if self.role == "Staff":
            self.tabview.delete("Quản Lý Kho")
            
        # Load dữ liệu ban đầu
        self.load_products_to_pos()
        self.load_data_manage()

    # =========================================================
    # TAB 1: NGHIỆP VỤ BÁN HÀNG (POS)
    # =========================================================
    def setup_pos_tab(self):
        frame_left = ctk.CTkFrame(self.tab_pos, width=450)
        frame_left.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        
        frame_right = ctk.CTkFrame(self.tab_pos, width=450)
        frame_right.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        # --- Cột Trái: Chọn món ---
        ctk.CTkLabel(frame_left, text="CHỌN MÓN", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=20)
        
        self.cb_products = ctk.CTkComboBox(frame_left, width=350, font=ctk.CTkFont(size=14))
        self.cb_products.pack(pady=10)
        
        self.txt_qty = ctk.CTkEntry(frame_left, placeholder_text="Nhập số lượng...", width=350, font=ctk.CTkFont(size=14))
        self.txt_qty.pack(pady=10)
        
        btn_add = ctk.CTkButton(frame_left, text="Thêm vào hóa đơn", fg_color="#28a745", hover_color="#218838", command=self.add_to_cart)
        btn_add.pack(pady=20)
        
        btn_clear_cart = ctk.CTkButton(frame_left, text="Làm mới giỏ hàng", fg_color="#6c757d", hover_color="#5a6268", command=self.clear_cart)
        btn_clear_cart.pack(pady=5)

        # --- Cột Phải: Hóa đơn ---
        ctk.CTkLabel(frame_right, text="HÓA ĐƠN TẠM TÍNH", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=10)
        
        self.txt_bill = ctk.CTkTextbox(frame_right, width=400, height=350, font=ctk.CTkFont(size=14))
        self.txt_bill.pack(pady=10)
        self.txt_bill.insert("0.0", "--- Hóa đơn trống ---\n")
        
        self.lbl_total = ctk.CTkLabel(frame_right, text="Tổng tiền: 0 VNĐ", font=ctk.CTkFont(size=20, weight="bold"), text_color="#dc3545")
        self.lbl_total.pack(pady=10)
        
        btn_checkout = ctk.CTkButton(frame_right, text="THANH TOÁN", height=50, font=ctk.CTkFont(size=16, weight="bold"), command=self.checkout)
        btn_checkout.pack(pady=10, fill="x", padx=40)

    def load_products_to_pos(self):
        """Lấy danh sách sản phẩm từ DB đưa vào Combobox (Định dạng: ID - Tên - Giá)"""
        conn = database.get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT ProductID, ProductName, Price, Stock FROM Products WHERE Stock > 0")
            rows = cursor.fetchall()
            
            product_list = []
            for r in rows:
                product_list.append(f"{r[0]} - {r[1]} - {int(r[2])} VND")
            
            self.cb_products.configure(values=product_list)
            if product_list:
                self.cb_products.set(product_list[0])
            conn.close()

    def add_to_cart(self):
        """Xử lý khi bấm nút Thêm vào hóa đơn"""
        selected = self.cb_products.get()
        qty_str = self.txt_qty.get()
        
        if not selected or not qty_str:
            messagebox.showwarning("Lỗi", "Vui lòng chọn món và nhập số lượng!")
            return
            
        try:
            qty = int(qty_str)
            if qty <= 0: raise ValueError
        except ValueError:
            messagebox.showerror("Lỗi", "Số lượng phải là số nguyên dương!")
            return
            
        # Tách chuỗi để lấy ID, Tên, Giá (VD: "1 - Cà phê - 20000 VND")
        parts = selected.split(" - ")
        p_id = int(parts[0])
        p_name = parts[1]
        p_price = int(parts[2].replace(" VND", ""))
        
        subtotal = qty * p_price
        
        # Thêm vào mảng tạm
        self.cart.append({
            "id": p_id,
            "name": p_name,
            "qty": qty,
            "price": p_price,
            "subtotal": subtotal
        })
        
        self.total_amount += subtotal
        self.update_bill_ui()
        self.txt_qty.delete(0, 'end')

    def update_bill_ui(self):
        """Cập nhật lại Textbox hiển thị hóa đơn"""
        self.txt_bill.delete("0.0", 'end')
        self.txt_bill.insert("end", f"{'TÊN MÓN':<20} | {'SL':<5} | {'THÀNH TIỀN'}\n")
        self.txt_bill.insert("end", "-"*45 + "\n")
        
        for item in self.cart:
            self.txt_bill.insert("end", f"{item['name']:<20} | {item['qty']:<5} | {item['subtotal']:,} VND\n")
            
        self.lbl_total.configure(text=f"Tổng tiền: {self.total_amount:,} VNĐ")

    def clear_cart(self):
        self.cart = []
        self.total_amount = 0
        self.update_bill_ui()

    def checkout(self):
        """Xử lý Thanh Toán và lưu vào Database (Transaction)"""
        if len(self.cart) == 0:
            messagebox.showwarning("Cảnh báo", "Giỏ hàng đang trống!")
            return
            
        if not messagebox.askyesno("Xác nhận", f"Xác nhận thanh toán hóa đơn: {self.total_amount:,} VNĐ?"):
            return
            
        conn = database.get_connection()
        if not conn: return
        
        try:
            cursor = conn.cursor()
            
            # 1. Tạo Hóa đơn tổng (Lấy OrderID vừa tạo ra)
            cursor.execute("INSERT INTO Orders (TotalAmount, CreatedBy) OUTPUT INSERTED.OrderID VALUES (?, ?)", 
                           (self.total_amount, self.username))
            order_id = cursor.fetchone()[0]
            
            # 2. Lưu Chi tiết hóa đơn và Trừ tồn kho
            for item in self.cart:
                # Lưu OrderDetails
                cursor.execute("INSERT INTO OrderDetails (OrderID, ProductID, Quantity, Price) VALUES (?, ?, ?, ?)",
                               (order_id, item['id'], item['qty'], item['price']))
                # Trừ Stock trong Products
                cursor.execute("UPDATE Products SET Stock = Stock - ? WHERE ProductID = ?",
                               (item['qty'], item['id']))
                
            # 3. Chốt giao dịch (Commit)
            conn.commit()
            messagebox.showinfo("Thành công", f"Thanh toán thành công!\nMã hóa đơn: {order_id}")
            self.clear_cart()
            self.load_products_to_pos() # Cập nhật lại danh sách (để lấy tồn kho mới)
            self.load_data_manage()     # Cập nhật lại tab Quản lý
            
        except Exception as e:
            conn.rollback() # Nếu có lỗi, hoàn tác mọi thao tác DB
            messagebox.showerror("Lỗi Giao Dịch", f"Đã xảy ra lỗi, giao dịch bị hủy: {e}")
        finally:
            conn.close()

    # =========================================================
    # TAB 2: QUẢN LÝ KHO (CRUD)
    # =========================================================
    def setup_manage_tab(self):
        self.selected_id = None
        
        frame_input = ctk.CTkFrame(self.tab_manage)
        frame_input.pack(pady=10, fill="x", padx=20)

        self.txt_name = ctk.CTkEntry(frame_input, placeholder_text="Tên món", width=200)
        self.txt_name.grid(row=0, column=0, padx=10, pady=10)

        self.cb_category = ctk.CTkComboBox(frame_input, values=["Đồ uống", "Đồ ăn", "Đồ ăn vặt"], width=200)
        self.cb_category.grid(row=0, column=1, padx=10, pady=10)

        self.txt_price = ctk.CTkEntry(frame_input, placeholder_text="Giá tiền (VNĐ)", width=200)
        self.txt_price.grid(row=0, column=2, padx=10, pady=10)

        self.txt_stock = ctk.CTkEntry(frame_input, placeholder_text="Số lượng tồn", width=200)
        self.txt_stock.grid(row=0, column=3, padx=10, pady=10)

        frame_btns = ctk.CTkFrame(self.tab_manage, fg_color="transparent")
        frame_btns.pack(pady=10)
        
        ctk.CTkButton(frame_btns, text="Thêm mới", command=self.add_product).grid(row=0, column=0, padx=10)
        ctk.CTkButton(frame_btns, text="Cập nhật", fg_color="#ffc107", text_color="black", hover_color="#e0a800", command=self.update_product).grid(row=0, column=1, padx=10)
        ctk.CTkButton(frame_btns, text="Xóa", fg_color="#dc3545", hover_color="#c82333", command=self.delete_product).grid(row=0, column=2, padx=10)
        ctk.CTkButton(frame_btns, text="Xóa trắng Form", fg_color="gray", command=self.clear_form).grid(row=0, column=3, padx=10)

        # Style cho Treeview vì CustomTkinter không có Table tích hợp
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", rowheight=25, font=("Arial", 11))
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"))

        columns = ("ID", "Tên món", "Danh mục", "Giá", "Tồn kho")
        self.tree = ttk.Treeview(self.tab_manage, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150 if col != "ID" else 50, anchor="center")
        
        self.tree.pack(pady=10, fill="both", expand=True, padx=20)
        self.tree.bind("<ButtonRelease-1>", self.get_selected_row)

    # Các hàm CRUD của Quản lý Kho (Giữ nguyên logic cũ)
    def load_data_manage(self):
        for row in self.tree.get_children(): self.tree.delete(row)
        conn = database.get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Products")
            for row in cursor.fetchall():
                self.tree.insert("", "end", values=(row[0], row[1], row[2], int(row[3]), row[4]))
            conn.close()

    def get_selected_row(self, event):
        item = self.tree.focus()
        if not item: return
        data = self.tree.item(item, "values")
        self.clear_form()
        self.selected_id = data[0]
        self.txt_name.insert(0, data[1])
        self.cb_category.set(data[2])
        self.txt_price.insert(0, data[3])
        self.txt_stock.insert(0, data[4])

    def clear_form(self):
        self.selected_id = None
        self.txt_name.delete(0, 'end')
        self.cb_category.set('Đồ uống')
        self.txt_price.delete(0, 'end')
        self.txt_stock.delete(0, 'end')

    def add_product(self):
        # Code thêm sản phẩm (có kiểm tra dữ liệu rỗng)
        try:
            name, cat = self.txt_name.get(), self.cb_category.get()
            price, stock = int(self.txt_price.get()), int(self.txt_stock.get())
            
            conn = database.get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO Products (ProductName, Category, Price, Stock) VALUES (?, ?, ?, ?)", 
                               (name, cat, price, stock))
                conn.commit()
                messagebox.showinfo("Thành công", "Đã thêm!")
                self.clear_form(); self.load_data_manage(); self.load_products_to_pos()
                conn.close()
        except Exception:
            messagebox.showerror("Lỗi", "Vui lòng kiểm tra lại thông tin (Giá và Kho phải là số).")

    def update_product(self):
        if not self.selected_id: return
        try:
            name, cat = self.txt_name.get(), self.cb_category.get()
            price, stock = int(self.txt_price.get()), int(self.txt_stock.get())
            
            conn = database.get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("UPDATE Products SET ProductName=?, Category=?, Price=?, Stock=? WHERE ProductID=?", 
                               (name, cat, price, stock, self.selected_id))
                conn.commit()
                messagebox.showinfo("Thành công", "Đã cập nhật!")
                self.clear_form(); self.load_data_manage(); self.load_products_to_pos()
                conn.close()
        except Exception:
             messagebox.showerror("Lỗi", "Lỗi dữ liệu nhập.")

    def delete_product(self):
        if not self.selected_id: return
        if messagebox.askyesno("Xác nhận", "Xóa món này?"):
            conn = database.get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM Products WHERE ProductID=?", (self.selected_id,))
                conn.commit()
                self.clear_form(); self.load_data_manage(); self.load_products_to_pos()
                conn.close()

if __name__ == "__main__":
    app = MainWindow(role="Admin")
    app.mainloop()