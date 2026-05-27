import pyodbc

# ==============================================================================
# CẤU HÌNH KẾT NỐI DATABASE
# Lưu ý: Cần đổi SERVER_NAME phù hợp với máy tính chạy SQL Server của bạn.
# Ví dụ: SERVER_NAME = r'.\SQLEXPRESS' hoặc tên máy tính 'DESKTOP-XXXX'
# ==============================================================================
SERVER_NAME = r'NGUYENDUCJUY' 
DATABASE_NAME = 'DB_CafeTLU'

def get_connection():
    """
    Hàm này dùng để tạo và trả về một kết nối (connection) đến SQL Server.
    Sử dụng thư viện pyodbc và Windows Authentication.
    """
    try:
        # Chuỗi kết nối (Connection String)
        # Trusted_Connection=yes nghĩa là sử dụng quyền Windows hiện tại để đăng nhập (không cần sa/password)
        # ODBC Driver 17 for SQL Server là driver phổ biến nhất hiện nay, cần cài đặt sẵn trên máy.
        conn_string = f"""
            DRIVER={{ODBC Driver 17 for SQL Server}};
            SERVER={SERVER_NAME};
            DATABASE={DATABASE_NAME};
            Trusted_Connection=yes;
        """
        
        # Thực hiện kết nối
        conn = pyodbc.connect(conn_string)
        return conn
    except Exception as e:
        # In lỗi ra màn hình console (Terminal) để lập trình viên dễ dàng gỡ lỗi (debug)
        print(f"Lỗi kết nối cơ sở dữ liệu: {e}")
        return None

# ==============================================================================
# Phần test thử kết nối độc lập (Chỉ chạy khi nhấn Run file database.py)
# ==============================================================================
if __name__ == "__main__":
    print("Đang thử kết nối đến cơ sở dữ liệu...")
    conn = get_connection()
    if conn:
        print("=> THÀNH CÔNG: Đã kết nối được tới DB_CafeTLU!")
        conn.close() # Nhớ đóng kết nối sau khi test xong
    else:
        print("=> THẤT BẠI: Vui lòng kiểm tra lại SERVER_NAME, xem DB đã được tạo chưa, hoặc đã cài ODBC Driver 17 chưa.")
