-- this is to create the database + tables + sample data.

CREATE DATABASE IF NOT EXISTS project;
USE project;

CREATE TABLE IF NOT EXISTS customer_data (
    ID        INT PRIMARY KEY AUTO_INCREMENT,
    NAME      VARCHAR(50),
    PASSWORD  VARCHAR(50),
    EMAIL     VARCHAR(50),
    MOBILE_NO VARCHAR(10)
);

CREATE TABLE IF NOT EXISTS purchase_data (
    ID        BIGINT PRIMARY KEY AUTO_INCREMENT,
    NAME      VARCHAR(50),
    MOBILE_NO BIGINT,
    PURCHASE  VARCHAR(50),
    REVIEW    VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS grocery (
    ID           INT PRIMARY KEY AUTO_INCREMENT,
    PRODUCT_NAME VARCHAR(100),
    PRICE        DECIMAL(10,2),
    QUANTITY     INT
);

CREATE TABLE IF NOT EXISTS clothes (
    ID           INT PRIMARY KEY AUTO_INCREMENT,
    PRODUCT_NAME VARCHAR(100),
    PRICE        DECIMAL(10,2),
    QUANTITY     INT
);

CREATE TABLE IF NOT EXISTS cosmetics (
    ID           INT PRIMARY KEY AUTO_INCREMENT,
    PRODUCT_NAME VARCHAR(100),
    PRICE        DECIMAL(10,2),
    QUANTITY     INT
);

CREATE TABLE IF NOT EXISTS drinks (
    ID           INT PRIMARY KEY AUTO_INCREMENT,
    PRODUCT_NAME VARCHAR(100),
    PRICE        DECIMAL(10,2),
    QUANTITY     INT
);

-- Sample data
INSERT INTO grocery (PRODUCT_NAME, PRICE, QUANTITY) VALUES
  ('Rice (1 kg)', 60.00, 100), ('Wheat Flour', 45.00, 80),
  ('Sugar (1 kg)', 42.00, 120), ('Salt (1 kg)', 20.00, 150),
  ('Cooking Oil (1L)', 110.00, 60);

INSERT INTO clothes (PRODUCT_NAME, PRICE, QUANTITY) VALUES
  ('Cotton T-Shirt', 299.00, 50), ('Denim Jeans', 799.00, 30),
  ('Formal Shirt', 599.00, 40), ('Kurti', 449.00, 35),
  ('Woolen Sweater', 699.00, 25);

INSERT INTO cosmetics (PRODUCT_NAME, PRICE, QUANTITY) VALUES
  ('Face Cream', 199.00, 60), ('Shampoo', 149.00, 80),
  ('Lipstick', 249.00, 45), ('Moisturiser', 299.00, 55),
  ('Sunscreen SPF50', 349.00, 40);

INSERT INTO drinks (PRODUCT_NAME, PRICE, QUANTITY) VALUES
  ('Coca-Cola 500ml', 40.00, 200), ('Mineral Water', 20.00, 300),
  ('Orange Juice', 60.00, 100), ('Green Tea', 80.00, 80),
  ('Energy Drink', 110.00, 70);
