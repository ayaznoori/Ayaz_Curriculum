-- Seller A tables for subqueries, CASE and NULL handling, invented for teaching (SQLite or MySQL 8.0).
DROP TABLE IF EXISTS shop_a_catalog;
CREATE TABLE shop_a_catalog (
  product_id INT PRIMARY KEY,
  title VARCHAR(40) NOT NULL,
  category VARCHAR(20) NOT NULL,
  price_rupees INT NOT NULL
);
INSERT INTO shop_a_catalog VALUES (1, 'Cotton Kurta Red', 'kurta', 499);
INSERT INTO shop_a_catalog VALUES (2, 'Linen Kurta Blue', 'kurta', 650);
INSERT INTO shop_a_catalog VALUES (3, 'Festival Kurta Green', 'kurta', 799);
INSERT INTO shop_a_catalog VALUES (4, 'Printed Kurti Yellow', 'kurta', 549);
INSERT INTO shop_a_catalog VALUES (5, 'Straight Kurta Black', 'kurta', 599);
INSERT INTO shop_a_catalog VALUES (6, 'Round Neck Tee White', 'tee', 299);
INSERT INTO shop_a_catalog VALUES (7, 'Graphic Tee Black', 'tee', 349);
INSERT INTO shop_a_catalog VALUES (8, 'Polo T-Shirt Green', 'tee', 449);
INSERT INTO shop_a_catalog VALUES (9, 'Silk Dupatta Gold', 'dupatta', 450);
INSERT INTO shop_a_catalog VALUES (10, 'Cotton Dupatta Pink', 'dupatta', 275);
INSERT INTO shop_a_catalog VALUES (11, 'Zari Silk Saree Maroon', 'saree', 1899);
INSERT INTO shop_a_catalog VALUES (12, 'Cotton Saree Blue', 'saree', 999);
INSERT INTO shop_a_catalog VALUES (13, 'Slim Fit Jeans Blue', 'jeans', 899);
INSERT INTO shop_a_catalog VALUES (14, 'Straight Jeans Black', 'jeans', 949);
INSERT INTO shop_a_catalog VALUES (15, 'Casual Sneakers Black', 'shoes', 799);
INSERT INTO shop_a_catalog VALUES (16, 'Running Shoes White', 'shoes', 1199);
INSERT INTO shop_a_catalog VALUES (17, 'Canvas Backpack Navy', 'bag', 1299);
INSERT INTO shop_a_catalog VALUES (18, 'Laptop Sling Bag Grey', 'bag', 1099);
INSERT INTO shop_a_catalog VALUES (19, 'Linen Kurta Beige', 'kurta', 699);
INSERT INTO shop_a_catalog VALUES (20, 'Festival Kurta Orange', 'kurta', 849);
INSERT INTO shop_a_catalog VALUES (21, 'Striped Tee Navy', 'tee', 379);
INSERT INTO shop_a_catalog VALUES (22, 'Printed Dupatta Red', 'dupatta', 325);
INSERT INTO shop_a_catalog VALUES (23, 'Silk Saree Green', 'saree', 2499);
INSERT INTO shop_a_catalog VALUES (24, 'Denim Jeans Grey', 'jeans', 999);
INSERT INTO shop_a_catalog VALUES (25, 'Trail Sneakers Blue', 'shoes', 1399);
INSERT INTO shop_a_catalog VALUES (26, 'Mini Backpack Pink', 'bag', 899);
INSERT INTO shop_a_catalog VALUES (27, 'Cotton Kurta White', 'kurta', 479);
INSERT INTO shop_a_catalog VALUES (28, 'Oversized Tee Cream', 'tee', 399);
INSERT INTO shop_a_catalog VALUES (29, 'Block Print Dupatta Blue', 'dupatta', 375);
INSERT INTO shop_a_catalog VALUES (30, 'Tote Bag Beige', 'bag', 599);

DROP TABLE IF EXISTS shop_a_buyers;
CREATE TABLE shop_a_buyers (
  buyer_id INT PRIMARY KEY,
  buyer_name VARCHAR(40) NOT NULL,
  city_code CHAR(3) NOT NULL
);
INSERT INTO shop_a_buyers VALUES (1, 'Karthik Singh', 'MUM');
INSERT INTO shop_a_buyers VALUES (2, 'Sneha Iyer', 'HYD');
INSERT INTO shop_a_buyers VALUES (3, 'Meera Iyer', 'PNQ');
INSERT INTO shop_a_buyers VALUES (4, 'Divya Das', 'BLR');
INSERT INTO shop_a_buyers VALUES (5, 'Imran Reddy', 'MUM');
INSERT INTO shop_a_buyers VALUES (6, 'Neha Das', 'BLR');
INSERT INTO shop_a_buyers VALUES (7, 'Ananya Shah', 'MUM');
INSERT INTO shop_a_buyers VALUES (8, 'Rohan Rao', 'DEL');
INSERT INTO shop_a_buyers VALUES (9, 'Priya Patel', 'MUM');
INSERT INTO shop_a_buyers VALUES (10, 'Lakshmi Khan', 'HYD');
INSERT INTO shop_a_buyers VALUES (11, 'Suresh Iyer', 'PNQ');
INSERT INTO shop_a_buyers VALUES (12, 'Arjun Reddy', 'DEL');
INSERT INTO shop_a_buyers VALUES (13, 'Priya Singh', 'HYD');
INSERT INTO shop_a_buyers VALUES (14, 'Nikhil Iyer', 'PNQ');
INSERT INTO shop_a_buyers VALUES (15, 'Neha Singh', 'PNQ');
INSERT INTO shop_a_buyers VALUES (16, 'Imran Gupta', 'MUM');
INSERT INTO shop_a_buyers VALUES (17, 'Vikram Rao', 'MUM');
INSERT INTO shop_a_buyers VALUES (18, 'Neha Khan', 'PNQ');
INSERT INTO shop_a_buyers VALUES (19, 'Farah Reddy', 'BLR');
INSERT INTO shop_a_buyers VALUES (20, 'Farah Patel', 'HYD');
INSERT INTO shop_a_buyers VALUES (21, 'Neha Joshi', 'DEL');
INSERT INTO shop_a_buyers VALUES (22, 'Suresh Das', 'BLR');
INSERT INTO shop_a_buyers VALUES (23, 'Sneha Patel', 'DEL');
INSERT INTO shop_a_buyers VALUES (24, 'Rohan Patel', 'PNQ');
INSERT INTO shop_a_buyers VALUES (25, 'Divya Nair', 'DEL');
INSERT INTO shop_a_buyers VALUES (26, 'Vikram Patel', 'PNQ');
INSERT INTO shop_a_buyers VALUES (27, 'Sneha Reddy', 'DEL');
INSERT INTO shop_a_buyers VALUES (28, 'Vikram Iyer', 'DEL');
INSERT INTO shop_a_buyers VALUES (29, 'Meera Shah', 'PNQ');
INSERT INTO shop_a_buyers VALUES (30, 'Imran Iyer', 'PNQ');
INSERT INTO shop_a_buyers VALUES (31, 'Rohan Nair', 'DEL');
INSERT INTO shop_a_buyers VALUES (32, 'Arjun Singh', 'PNQ');
INSERT INTO shop_a_buyers VALUES (33, 'Sneha Das', 'DEL');
INSERT INTO shop_a_buyers VALUES (34, 'Nikhil Gupta', 'HYD');
INSERT INTO shop_a_buyers VALUES (35, 'Kavya Rao', 'BLR');
INSERT INTO shop_a_buyers VALUES (36, 'Ananya Patel', 'MUM');

DROP TABLE IF EXISTS shop_a_orders;
CREATE TABLE shop_a_orders (
  order_id INT PRIMARY KEY,
  shop_code VARCHAR(10) NOT NULL,
  product_id INT NOT NULL,
  buyer_id INT NULL,
  qty INT NOT NULL,
  amount_rupees INT NOT NULL,
  discount_rupees INT NULL,
  coupon_code VARCHAR(12) NULL,
  order_date DATE NOT NULL
);
INSERT INTO shop_a_orders VALUES (1, 'SHOP-A', 18, 32, 2, 2198, NULL, 'FEST10', '2026-02-11');
INSERT INTO shop_a_orders VALUES (2, 'SHOP-A', 9, 6, 1, 450, 0, NULL, '2026-02-11');
INSERT INTO shop_a_orders VALUES (3, 'SHOP-A', 27, 15, 1, 479, 50, NULL, '2026-02-10');
INSERT INTO shop_a_orders VALUES (4, 'SHOP-A', 15, 27, 1, 799, 0, 'FEST10', '2026-02-12');
INSERT INTO shop_a_orders VALUES (5, 'SHOP-A', 27, 10, 3, 1437, 150, 'SALE5', '2026-02-12');
INSERT INTO shop_a_orders VALUES (6, 'SHOP-A', 11, 27, 2, 3798, 25, '', '2026-02-12');
INSERT INTO shop_a_orders VALUES (7, 'SHOP-A', 18, 23, 1, 1099, 0, '', '2026-02-11');
INSERT INTO shop_a_orders VALUES (8, 'SHOP-A', 23, 30, 1, 2499, 0, 'FEST10', '2026-02-13');
INSERT INTO shop_a_orders VALUES (9, 'SHOP-A', 27, 11, 1, 479, NULL, 'NEWUSER', '2026-02-13');
INSERT INTO shop_a_orders VALUES (10, 'SHOP-A', 6, 16, 2, 598, 50, 'NEWUSER', '2026-02-12');
INSERT INTO shop_a_orders VALUES (11, 'SHOP-A', 22, 33, 2, 650, NULL, 'FEST10', '2026-02-13');
INSERT INTO shop_a_orders VALUES (12, 'SHOP-A', 14, NULL, 1, 949, 100, 'SALE5', '2026-02-14');
INSERT INTO shop_a_orders VALUES (13, 'SHOP-A', 21, 19, 2, 758, 0, 'FEST10', '2026-02-13');
INSERT INTO shop_a_orders VALUES (14, 'SHOP-A', 2, 33, 1, 650, 25, '', '2026-02-14');
INSERT INTO shop_a_orders VALUES (15, 'SHOP-A', 6, 33, 2, 598, 0, 'NEWUSER', '2026-02-15');
INSERT INTO shop_a_orders VALUES (16, 'SHOP-A', 9, 19, 2, 900, 150, 'NEWUSER', '2026-02-14');
INSERT INTO shop_a_orders VALUES (17, 'SHOP-A', 18, 30, 1, 1099, 100, 'FEST10', '2026-02-14');
INSERT INTO shop_a_orders VALUES (18, 'SHOP-A', 9, 2, 3, 1350, 0, NULL, '2026-02-15');
INSERT INTO shop_a_orders VALUES (19, 'SHOP-A', 2, 11, 1, 650, 0, 'SALE5', '2026-02-16');
INSERT INTO shop_a_orders VALUES (20, 'SHOP-A', 3, 36, 1, 799, 0, NULL, '2026-02-16');
INSERT INTO shop_a_orders VALUES (21, 'SHOP-A', 29, 3, 2, 750, 75, 'NEWUSER', '2026-02-15');
INSERT INTO shop_a_orders VALUES (22, 'SHOP-A', 1, 25, 1, 499, 200, 'SALE5', '2026-02-15');
INSERT INTO shop_a_orders VALUES (23, 'SHOP-A', 3, 27, 1, 799, 25, 'SALE5', '2026-02-17');
INSERT INTO shop_a_orders VALUES (24, 'SHOP-A', 2, 4, 1, 650, 150, '', '2026-02-16');
INSERT INTO shop_a_orders VALUES (25, 'SHOP-A', 19, 22, 1, 699, 75, 'FEST10', '2026-02-17');
INSERT INTO shop_a_orders VALUES (26, 'SHOP-A', 6, 4, 2, 598, 200, 'FEST10', '2026-02-17');
INSERT INTO shop_a_orders VALUES (27, 'SHOP-A', 7, 7, 2, 698, 25, NULL, '2026-02-18');
INSERT INTO shop_a_orders VALUES (28, 'SHOP-A', 1, 26, 2, 998, NULL, 'FEST10', '2026-02-18');
INSERT INTO shop_a_orders VALUES (29, 'SHOP-A', 1, 3, 1, 499, 0, 'FEST10', '2026-02-18');
INSERT INTO shop_a_orders VALUES (30, 'SHOP-A', 11, 14, 1, 1899, 100, 'SALE5', '2026-02-18');
INSERT INTO shop_a_orders VALUES (31, 'SHOP-A', 26, 29, 1, 899, 50, 'SALE5', '2026-02-18');
INSERT INTO shop_a_orders VALUES (32, 'SHOP-A', 21, 25, 1, 379, 0, 'FEST10', '2026-02-19');
INSERT INTO shop_a_orders VALUES (33, 'SHOP-A', 27, 1, 1, 479, NULL, '', '2026-02-18');
INSERT INTO shop_a_orders VALUES (34, 'SHOP-A', 15, 3, 1, 799, 150, NULL, '2026-02-20');
INSERT INTO shop_a_orders VALUES (35, 'SHOP-A', 17, 12, 3, 3897, NULL, 'NEWUSER', '2026-02-19');
INSERT INTO shop_a_orders VALUES (36, 'SHOP-A', 11, 21, 1, 1899, 0, 'NEWUSER', '2026-02-20');
INSERT INTO shop_a_orders VALUES (37, 'SHOP-A', 12, 28, 2, 1998, 75, '', '2026-02-20');
INSERT INTO shop_a_orders VALUES (38, 'SHOP-A', 9, 28, 1, 450, 50, 'FEST10', '2026-02-21');
INSERT INTO shop_a_orders VALUES (39, 'SHOP-A', 23, 19, 1, 2499, 100, 'FEST10', '2026-02-20');
INSERT INTO shop_a_orders VALUES (40, 'SHOP-A', 19, 21, 2, 1398, 100, '', '2026-02-20');
INSERT INTO shop_a_orders VALUES (41, 'SHOP-A', 17, 20, 1, 1299, 150, '', '2026-02-20');
INSERT INTO shop_a_orders VALUES (42, 'SHOP-A', 14, 33, 2, 1898, 50, 'FEST10', '2026-02-21');
INSERT INTO shop_a_orders VALUES (43, 'SHOP-A', 13, 32, 1, 899, 100, 'SALE5', '2026-02-22');
INSERT INTO shop_a_orders VALUES (44, 'SHOP-A', 3, NULL, 2, 1598, 50, NULL, '2026-02-22');
INSERT INTO shop_a_orders VALUES (45, 'SHOP-A', 1, 8, 3, 1497, 150, 'SALE5', '2026-02-23');
INSERT INTO shop_a_orders VALUES (46, 'SHOP-A', 1, 5, 1, 499, 100, 'FEST10', '2026-02-23');
INSERT INTO shop_a_orders VALUES (47, 'SHOP-A', 2, 4, 2, 1300, 100, 'SALE5', '2026-02-22');
INSERT INTO shop_a_orders VALUES (48, 'SHOP-A', 6, 11, 1, 299, NULL, 'SALE5', '2026-02-23');
INSERT INTO shop_a_orders VALUES (49, 'SHOP-A', 6, 4, 2, 598, 50, '', '2026-02-24');
INSERT INTO shop_a_orders VALUES (50, 'SHOP-A', 2, 3, 2, 1300, 75, 'FEST10', '2026-02-23');
INSERT INTO shop_a_orders VALUES (51, 'SHOP-A', 17, 8, 3, 3897, 25, 'NEWUSER', '2026-02-24');
INSERT INTO shop_a_orders VALUES (52, 'SHOP-A', 13, 2, 3, 2697, 75, '', '2026-02-23');
INSERT INTO shop_a_orders VALUES (53, 'SHOP-A', 15, 5, 1, 799, 100, 'NEWUSER', '2026-02-25');
INSERT INTO shop_a_orders VALUES (54, 'SHOP-A', 11, 18, 2, 3798, NULL, NULL, '2026-02-25');
INSERT INTO shop_a_orders VALUES (55, 'SHOP-A', 5, 30, 1, 599, 0, 'FEST10', '2026-02-24');
INSERT INTO shop_a_orders VALUES (56, 'SHOP-A', 6, 29, 1, 299, 50, 'FEST10', '2026-02-24');
INSERT INTO shop_a_orders VALUES (57, 'SHOP-A', 13, 10, 3, 2697, NULL, 'FEST10', '2026-02-26');
INSERT INTO shop_a_orders VALUES (58, 'SHOP-A', 8, 1, 1, 449, 150, 'FEST10', '2026-02-26');
INSERT INTO shop_a_orders VALUES (59, 'SHOP-A', 24, 5, 2, 1998, 0, 'FEST10', '2026-02-25');
INSERT INTO shop_a_orders VALUES (60, 'SHOP-A', 3, 23, 2, 1598, 25, 'NEWUSER', '2026-02-26');
INSERT INTO shop_a_orders VALUES (61, 'SHOP-A', 2, 22, 1, 650, 75, 'FEST10', '2026-02-27');
INSERT INTO shop_a_orders VALUES (62, 'SHOP-A', 23, 23, 1, 2499, 100, 'FEST10', '2026-02-27');
INSERT INTO shop_a_orders VALUES (63, 'SHOP-A', 6, 2, 2, 598, 150, 'FEST10', '2026-02-27');
INSERT INTO shop_a_orders VALUES (64, 'SHOP-A', 18, 14, 2, 2198, 200, 'SALE5', '2026-02-27');
INSERT INTO shop_a_orders VALUES (65, 'SHOP-A', 3, 27, 1, 799, NULL, 'SALE5', '2026-02-28');
INSERT INTO shop_a_orders VALUES (66, 'SHOP-A', 1, 25, 1, 499, 0, 'SALE5', '2026-02-27');
INSERT INTO shop_a_orders VALUES (67, 'SHOP-A', 17, 4, 1, 1299, NULL, 'FEST10', '2026-02-27');
INSERT INTO shop_a_orders VALUES (68, 'SHOP-A', 14, 26, 1, 949, 0, '', '2026-02-28');
INSERT INTO shop_a_orders VALUES (69, 'SHOP-A', 4, 5, 1, 549, 50, 'FEST10', '2026-03-01');
INSERT INTO shop_a_orders VALUES (70, 'SHOP-A', 3, 21, 1, 799, 25, 'SALE5', '2026-03-01');
INSERT INTO shop_a_orders VALUES (71, 'SHOP-A', 15, NULL, 2, 1598, 100, 'FEST10', '2026-02-28');
INSERT INTO shop_a_orders VALUES (72, 'SHOP-A', 1, 12, 1, 499, 50, NULL, '2026-03-02');
INSERT INTO shop_a_orders VALUES (73, 'SHOP-A', 17, 8, 1, 1299, 0, '', '2026-03-01');
INSERT INTO shop_a_orders VALUES (74, 'SHOP-A', 1, 20, 2, 998, 25, NULL, '2026-03-02');
INSERT INTO shop_a_orders VALUES (75, 'SHOP-A', 15, 20, 1, 799, NULL, 'FEST10', '2026-03-03');
INSERT INTO shop_a_orders VALUES (76, 'SHOP-A', 3, 18, 1, 799, 100, '', '2026-03-02');
INSERT INTO shop_a_orders VALUES (77, 'SHOP-A', 9, 21, 1, 450, 50, '', '2026-03-02');
INSERT INTO shop_a_orders VALUES (78, 'SHOP-A', 20, 26, 1, 849, 0, 'NEWUSER', '2026-03-03');
INSERT INTO shop_a_orders VALUES (79, 'SHOP-A', 24, 5, 1, 999, 50, 'FEST10', '2026-03-03');
INSERT INTO shop_a_orders VALUES (80, 'SHOP-A', 24, 30, 1, 999, 100, 'SALE5', '2026-03-03');
INSERT INTO shop_a_orders VALUES (81, 'SHOP-A', 15, 10, 1, 799, 0, 'FEST10', '2026-03-04');
INSERT INTO shop_a_orders VALUES (82, 'SHOP-A', 15, 12, 1, 799, 150, 'FEST10', '2026-03-03');
INSERT INTO shop_a_orders VALUES (83, 'SHOP-A', 2, 26, 2, 1300, 200, NULL, '2026-03-04');
INSERT INTO shop_a_orders VALUES (84, 'SHOP-A', 10, 28, 1, 275, 100, 'FEST10', '2026-03-04');
INSERT INTO shop_a_orders VALUES (85, 'SHOP-A', 16, 3, 2, 2398, 0, 'SALE5', '2026-03-05');
INSERT INTO shop_a_orders VALUES (86, 'SHOP-A', 1, 22, 2, 998, NULL, 'SALE5', '2026-03-05');
INSERT INTO shop_a_orders VALUES (87, 'SHOP-A', 9, 8, 1, 450, 200, 'FEST10', '2026-03-06');
INSERT INTO shop_a_orders VALUES (88, 'SHOP-A', 15, 36, 1, 799, 0, 'FEST10', '2026-03-05');
INSERT INTO shop_a_orders VALUES (89, 'SHOP-A', 1, 29, 3, 1497, 0, '', '2026-03-05');
INSERT INTO shop_a_orders VALUES (90, 'SHOP-A', 2, 34, 1, 650, 50, '', '2026-03-07');
INSERT INTO shop_a_orders VALUES (91, 'SHOP-A', 6, 21, 1, 299, 50, 'NEWUSER', '2026-03-06');
INSERT INTO shop_a_orders VALUES (92, 'SHOP-A', 17, 20, 1, 1299, 100, NULL, '2026-03-06');
INSERT INTO shop_a_orders VALUES (93, 'SHOP-A', 1, 7, 1, 499, 150, 'SALE5', '2026-03-06');
INSERT INTO shop_a_orders VALUES (94, 'SHOP-A', 27, 36, 1, 479, 50, 'FEST10', '2026-03-08');
INSERT INTO shop_a_orders VALUES (95, 'SHOP-A', 30, 4, 1, 599, 100, '', '2026-03-08');
INSERT INTO shop_a_orders VALUES (96, 'SHOP-A', 2, 20, 1, 650, NULL, '', '2026-03-08');
INSERT INTO shop_a_orders VALUES (97, 'SHOP-A', 3, 20, 1, 799, 25, 'FEST10', '2026-03-08');
INSERT INTO shop_a_orders VALUES (98, 'SHOP-A', 23, 16, 1, 2499, NULL, 'FEST10', '2026-03-08');
INSERT INTO shop_a_orders VALUES (99, 'SHOP-A', 13, 18, 2, 1798, 0, 'FEST10', '2026-03-08');
INSERT INTO shop_a_orders VALUES (100, 'SHOP-A', 6, 13, 2, 598, 100, 'SALE5', '2026-03-09');
INSERT INTO shop_a_orders VALUES (101, 'SHOP-A', 15, 7, 1, 799, 0, 'NEWUSER', '2026-03-09');
INSERT INTO shop_a_orders VALUES (102, 'SHOP-A', 1, 30, 3, 1497, 100, 'SALE5', '2026-03-09');
INSERT INTO shop_a_orders VALUES (103, 'SHOP-A', 12, 25, 1, 999, 0, '', '2026-03-10');
INSERT INTO shop_a_orders VALUES (104, 'SHOP-A', 19, 7, 1, 699, 0, 'FEST10', '2026-03-09');
INSERT INTO shop_a_orders VALUES (105, 'SHOP-A', 4, 36, 3, 1647, 100, 'SALE5', '2026-03-11');
INSERT INTO shop_a_orders VALUES (106, 'SHOP-A', 29, 2, 1, 375, 50, 'FEST10', '2026-03-11');
INSERT INTO shop_a_orders VALUES (107, 'SHOP-A', 24, 19, 2, 1998, 0, 'SALE5', '2026-03-11');
INSERT INTO shop_a_orders VALUES (108, 'SHOP-A', 12, 30, 1, 999, 50, 'FEST10', '2026-03-10');
INSERT INTO shop_a_orders VALUES (109, 'SHOP-A', 27, NULL, 1, 479, 200, 'FEST10', '2026-03-12');
INSERT INTO shop_a_orders VALUES (110, 'SHOP-A', 9, 14, 1, 450, 100, 'FEST10', '2026-03-11');
INSERT INTO shop_a_orders VALUES (111, 'SHOP-A', 5, 34, 1, 599, 0, '', '2026-03-11');
INSERT INTO shop_a_orders VALUES (112, 'SHOP-A', 15, 20, 1, 799, 0, 'NEWUSER', '2026-03-11');
INSERT INTO shop_a_orders VALUES (113, 'SHOP-A', 11, 21, 1, 1899, 25, 'FEST10', '2026-03-13');
INSERT INTO shop_a_orders VALUES (114, 'SHOP-A', 2, 18, 1, 650, NULL, '', '2026-03-13');
INSERT INTO shop_a_orders VALUES (115, 'SHOP-A', 12, 19, 1, 999, 150, 'NEWUSER', '2026-03-12');
INSERT INTO shop_a_orders VALUES (116, 'SHOP-A', 2, 4, 2, 1300, NULL, 'NEWUSER', '2026-03-13');
INSERT INTO shop_a_orders VALUES (117, 'SHOP-A', 6, 4, 1, 299, 0, NULL, '2026-03-14');
INSERT INTO shop_a_orders VALUES (118, 'SHOP-A', 15, 30, 2, 1598, 25, 'SALE5', '2026-03-13');
INSERT INTO shop_a_orders VALUES (119, 'SHOP-A', 8, 18, 1, 449, 200, NULL, '2026-03-14');
INSERT INTO shop_a_orders VALUES (120, 'SHOP-A', 15, 2, 2, 1598, NULL, '', '2026-03-15');
