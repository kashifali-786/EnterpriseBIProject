USE SalesDB;
GO

CREATE TABLE Sales (
    OrderId INT PRIMARY KEY,
    CustomerName VARCHAR(100),
    Region VARCHAR(50),
    Product VARCHAR(100),
    Category VARCHAR(50),
    Quantity INT,
    Price DECIMAL(10,2),
    OrderDate DATE,
    TotalAmount DECIMAL(10,2)
);