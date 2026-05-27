CREATE DATABASE DB_CafeTLU;
GO

USE DB_CafeTLU;
GO

-- =============================================
-- Bước 1: Tạo bảng Users (Người dùng)
-- Mục đích: Lưu trữ tài khoản đăng nhập và phân quyền (Admin / Staff)
-- =============================================
CREATE TABLE Users (
    UserID INT IDENTITY(1,1) PRIMARY KEY,
    Username NVARCHAR(50) UNIQUE NOT NULL,
    Password NVARCHAR(50) NOT NULL,
    Role NVARCHAR(20) NOT NULL -- Chỉ nhận giá trị 'Admin' hoặc 'Staff'
);
GO

-- =============================================
-- Bước 2: Tạo bảng Products (Sản phẩm)
-- Mục đích: Lưu trữ thông tin đồ uống, thức ăn của quán
-- =============================================
CREATE TABLE Products (
    ProductID INT IDENTITY(1,1) PRIMARY KEY,
    ProductName NVARCHAR(100) NOT NULL,
    Category NVARCHAR(50) NOT NULL,
    Price DECIMAL(18,0) NOT NULL,
    Stock INT NOT NULL
);
GO

-- =============================================
-- Bước 3: Thêm dữ liệu mẫu (Sample Data) để dễ test
-- =============================================
INSERT INTO Users (Username, Password, Role) VALUES 
('admin', '123456', 'Admin'),
('staff', '123456', 'Staff');
GO

INSERT INTO Products (ProductName, Category, Price, Stock) VALUES 
(N'Cà phê đen', N'Đồ uống', 20000, 50),
(N'Cà phê sữa', N'Đồ uống', 25000, 40),
(N'Bạc xỉu', N'Đồ uống', 30000, 30),
(N'Bánh mì xíu mại', N'Đồ ăn', 20000, 20),
(N'Hướng dương', N'Đồ ăn vặt', 15000, 100);
GO
