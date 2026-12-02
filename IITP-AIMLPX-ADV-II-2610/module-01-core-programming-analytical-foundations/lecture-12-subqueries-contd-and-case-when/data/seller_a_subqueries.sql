DROP TABLE IF EXISTS seller_a_orders;
DROP TABLE IF EXISTS seller_a_products;
DROP TABLE IF EXISTS seller_a_buyers;
CREATE TABLE seller_a_products (
  product_id INT PRIMARY KEY,
  product_code VARCHAR(20) NOT NULL,
  title VARCHAR(40) NOT NULL,
  category VARCHAR(10) NOT NULL,
  price_rupees INT NOT NULL
);
CREATE TABLE seller_a_buyers (
  buyer_id INT PRIMARY KEY,
  buyer_name VARCHAR(40) NOT NULL,
  city VARCHAR(20) NOT NULL
);
CREATE TABLE seller_a_orders (
  order_id INT PRIMARY KEY,
  buyer_id INT NULL,
  product_id INT NOT NULL,
  quantity INT NOT NULL,
  order_date DATE NOT NULL,
  discount_rs INT NULL,
  delivery_days INT NULL
);

INSERT INTO seller_a_products VALUES (1, 'KRT-0412-RD', 'Cotton Kurta Red', 'kurta', 499);
INSERT INTO seller_a_products VALUES (2, 'KRT-0891-BL', 'Linen Kurta Blue', 'kurta', 650);
INSERT INTO seller_a_products VALUES (3, 'KRT-1104-GR', 'Festival Kurta Green', 'kurta', 799);
INSERT INTO seller_a_products VALUES (4, 'KRT-1153-YL', 'Festival Kurta Yellow', 'kurta', 749);
INSERT INTO seller_a_products VALUES (5, 'KRT-1320-WH', 'Chikankari Kurta White', 'kurta', 1199);
INSERT INTO seller_a_products VALUES (6, 'KRT-1402-MR', 'Maroon Silk Kurta', 'kurta', 1499);
INSERT INTO seller_a_products VALUES (7, 'DUP-3300-GL', 'Silk Dupatta Gold', 'dupatta', 450);
INSERT INTO seller_a_products VALUES (8, 'DUP-4228-YL', 'Cotton Dupatta Yellow', 'dupatta', 249);
INSERT INTO seller_a_products VALUES (9, 'DUP-4410-PK', 'Net Dupatta Pink', 'dupatta', 349);
INSERT INTO seller_a_products VALUES (10, 'DUP-4502-BL', 'Block Print Dupatta', 'dupatta', 399);
INSERT INTO seller_a_products VALUES (11, 'TOP-2201-WH', 'Cotton Top White', 'top', 299);
INSERT INTO seller_a_products VALUES (12, 'TOP-2250-BK', 'Cotton Top Black', 'top', 329);
INSERT INTO seller_a_products VALUES (13, 'TOP-2318-RD', 'Ruffle Top Red', 'top', 549);
INSERT INTO seller_a_products VALUES (14, 'TOP-2390-GR', 'Linen Top Green', 'top', 599);
INSERT INTO seller_a_products VALUES (15, 'JNS-0688-BL', 'Straight Jeans Blue', 'jeans', 899);
INSERT INTO seller_a_products VALUES (16, 'JNS-0780-BK', 'Slim Fit Jeans Black', 'jeans', 1299);
INSERT INTO seller_a_products VALUES (17, 'JNS-4736-GY', 'Slim Fit Jeans Grey', 'jeans', 999);
INSERT INTO seller_a_products VALUES (18, 'JNS-5120-LB', 'Wide Leg Jeans', 'jeans', 1099);
INSERT INTO seller_a_products VALUES (19, 'BAG-1670-BL', 'Canvas Backpack', 'bag', 1299);
INSERT INTO seller_a_products VALUES (20, 'BAG-1702-TN', 'Tote Bag Tan', 'bag', 699);
INSERT INTO seller_a_products VALUES (21, 'BAG-1788-BK', 'Sling Bag Black', 'bag', 799);
INSERT INTO seller_a_products VALUES (22, 'BAG-1811-GR', 'Laptop Sleeve Grey', 'bag', 499);
INSERT INTO seller_a_products VALUES (23, 'SHO-0789-BK', 'Casual Sneakers Black', 'shoes', 799);
INSERT INTO seller_a_products VALUES (24, 'SHO-1519-WH', 'Running Shoes White', 'shoes', 1199);
INSERT INTO seller_a_products VALUES (25, 'SHO-1620-BR', 'Leather Sandals Brown', 'shoes', 899);
INSERT INTO seller_a_products VALUES (26, 'SHO-1702-RD', 'Kolhapuri Chappal Red', 'shoes', 649);
INSERT INTO seller_a_products VALUES (27, 'SHO-1811-GL', 'Gold Juttis', 'shoes', 549);
INSERT INTO seller_a_products VALUES (28, 'KRT-1555-OR', 'Orange Anarkali Kurta', 'kurta', 1799);
INSERT INTO seller_a_products VALUES (29, 'DUP-4620-GR', 'Georgette Dupatta Green', 'dupatta', 299);
INSERT INTO seller_a_products VALUES (30, 'TOP-2455-LV', 'Lavender Crop Top', 'top', 449);

INSERT INTO seller_a_buyers VALUES (1, 'Tara Nair', 'Pune');
INSERT INTO seller_a_buyers VALUES (2, 'Meera Nair', 'Bengaluru');
INSERT INTO seller_a_buyers VALUES (3, 'Meera Patel', 'Mumbai');
INSERT INTO seller_a_buyers VALUES (4, 'Sneha Rao', 'Delhi');
INSERT INTO seller_a_buyers VALUES (5, 'Dev Das', 'Chennai');
INSERT INTO seller_a_buyers VALUES (6, 'Neha Das', 'Hyderabad');
INSERT INTO seller_a_buyers VALUES (7, 'Pooja Menon', 'Kolkata');
INSERT INTO seller_a_buyers VALUES (8, 'Ananya Iyer', 'Ahmedabad');
INSERT INTO seller_a_buyers VALUES (9, 'Neha Singh', 'Pune');
INSERT INTO seller_a_buyers VALUES (10, 'Kabir Shah', 'Bengaluru');
INSERT INTO seller_a_buyers VALUES (11, 'Ananya Menon', 'Mumbai');
INSERT INTO seller_a_buyers VALUES (12, 'Priya Iyer', 'Delhi');
INSERT INTO seller_a_buyers VALUES (13, 'Neha Nair', 'Chennai');
INSERT INTO seller_a_buyers VALUES (14, 'Divya Das', 'Hyderabad');
INSERT INTO seller_a_buyers VALUES (15, 'Isha Khan', 'Kolkata');
INSERT INTO seller_a_buyers VALUES (16, 'Rohan Khan', 'Ahmedabad');
INSERT INTO seller_a_buyers VALUES (17, 'Meera Menon', 'Pune');
INSERT INTO seller_a_buyers VALUES (18, 'Vikram Das', 'Bengaluru');
INSERT INTO seller_a_buyers VALUES (19, 'Vikram Shah', 'Mumbai');
INSERT INTO seller_a_buyers VALUES (20, 'Tara Shah', 'Delhi');
INSERT INTO seller_a_buyers VALUES (21, 'Isha Singh', 'Chennai');
INSERT INTO seller_a_buyers VALUES (22, 'Kabir Iyer', 'Hyderabad');
INSERT INTO seller_a_buyers VALUES (23, 'Meera Das', 'Kolkata');
INSERT INTO seller_a_buyers VALUES (24, 'Nisha Das', 'Ahmedabad');
INSERT INTO seller_a_buyers VALUES (25, 'Tara Das', 'Pune');
INSERT INTO seller_a_buyers VALUES (26, 'Vikram Menon', 'Bengaluru');
INSERT INTO seller_a_buyers VALUES (27, 'Pooja Singh', 'Mumbai');
INSERT INTO seller_a_buyers VALUES (28, 'Isha Das', 'Delhi');
INSERT INTO seller_a_buyers VALUES (29, 'Arjun Nair', 'Chennai');
INSERT INTO seller_a_buyers VALUES (30, 'Kabir Das', 'Hyderabad');
INSERT INTO seller_a_buyers VALUES (31, 'Sneha Khan', 'Kolkata');
INSERT INTO seller_a_buyers VALUES (32, 'Meera Khan', 'Ahmedabad');
INSERT INTO seller_a_buyers VALUES (33, 'Aditya Menon', 'Pune');
INSERT INTO seller_a_buyers VALUES (34, 'Neha Shah', 'Bengaluru');
INSERT INTO seller_a_buyers VALUES (35, 'Karthik Shah', 'Mumbai');
INSERT INTO seller_a_buyers VALUES (36, 'Aditya Das', 'Delhi');

INSERT INTO seller_a_orders VALUES (1001, 35, 24, 1, '2026-03-14', 250, NULL);
INSERT INTO seller_a_orders VALUES (1002, 19, 29, 2, '2026-03-13', NULL, 0);
INSERT INTO seller_a_orders VALUES (1003, 1, 16, 3, '2026-02-25', 150, 3);
INSERT INTO seller_a_orders VALUES (1004, 28, 17, 1, '2026-02-27', NULL, 5);
INSERT INTO seller_a_orders VALUES (1005, 7, 28, 2, '2026-03-01', 100, 2);
INSERT INTO seller_a_orders VALUES (1006, 36, 26, 1, '2026-02-21', NULL, 4);
INSERT INTO seller_a_orders VALUES (1007, 21, 4, 2, '2026-02-07', NULL, 3);
INSERT INTO seller_a_orders VALUES (1008, 4, 11, 3, '2026-02-06', NULL, 2);
INSERT INTO seller_a_orders VALUES (1009, NULL, 24, 2, '2026-02-23', NULL, 6);
INSERT INTO seller_a_orders VALUES (1010, 8, 8, 1, '2026-02-17', NULL, 1);
INSERT INTO seller_a_orders VALUES (1011, 28, 2, 2, '2026-02-05', NULL, 3);
INSERT INTO seller_a_orders VALUES (1012, 1, 23, 3, '2026-02-20', 200, 6);
INSERT INTO seller_a_orders VALUES (1013, 10, 23, 2, '2026-03-04', NULL, 3);
INSERT INTO seller_a_orders VALUES (1014, 35, 8, 2, '2026-02-27', 100, 2);
INSERT INTO seller_a_orders VALUES (1015, 7, 16, 1, '2026-03-10', 150, 4);
INSERT INTO seller_a_orders VALUES (1016, 14, 5, 3, '2026-03-12', NULL, 1);
INSERT INTO seller_a_orders VALUES (1017, 27, 2, 2, '2026-02-15', NULL, 0);
INSERT INTO seller_a_orders VALUES (1018, 22, 24, 1, '2026-03-02', 50, 0);
INSERT INTO seller_a_orders VALUES (1019, 29, 16, 1, '2026-02-17', 100, 7);
INSERT INTO seller_a_orders VALUES (1020, 21, 24, 1, '2026-03-05', NULL, 4);
INSERT INTO seller_a_orders VALUES (1021, 10, 2, 3, '2026-02-22', 200, 5);
INSERT INTO seller_a_orders VALUES (1022, 13, 5, 3, '2026-03-09', 250, 3);
INSERT INTO seller_a_orders VALUES (1023, 3, 11, 1, '2026-02-16', NULL, 3);
INSERT INTO seller_a_orders VALUES (1024, NULL, 26, 1, '2026-02-10', NULL, 0);
INSERT INTO seller_a_orders VALUES (1025, 25, 5, 3, '2026-02-06', 100, 1);
INSERT INTO seller_a_orders VALUES (1026, 19, 20, 2, '2026-03-13', NULL, 5);
INSERT INTO seller_a_orders VALUES (1027, 17, 13, 2, '2026-03-14', NULL, NULL);
INSERT INTO seller_a_orders VALUES (1028, 6, 26, 1, '2026-03-09', 150, 5);
INSERT INTO seller_a_orders VALUES (1029, 28, 29, 3, '2026-02-14', NULL, 5);
INSERT INTO seller_a_orders VALUES (1030, 1, 11, 2, '2026-02-15', 250, 2);
INSERT INTO seller_a_orders VALUES (1031, 15, 11, 1, '2026-02-22', NULL, 0);
INSERT INTO seller_a_orders VALUES (1032, 26, 7, 1, '2026-03-05', NULL, 5);
INSERT INTO seller_a_orders VALUES (1033, 27, 1, 1, '2026-02-12', NULL, 2);
INSERT INTO seller_a_orders VALUES (1034, 2, 17, 1, '2026-02-26', NULL, 6);
INSERT INTO seller_a_orders VALUES (1035, 3, 3, 1, '2026-02-04', NULL, 4);
INSERT INTO seller_a_orders VALUES (1036, 28, 20, 3, '2026-02-10', NULL, 3);
INSERT INTO seller_a_orders VALUES (1037, 19, 11, 2, '2026-03-13', NULL, 5);
INSERT INTO seller_a_orders VALUES (1038, 2, 1, 2, '2026-02-15', 150, 4);
INSERT INTO seller_a_orders VALUES (1039, NULL, 1, 1, '2026-02-26', NULL, 3);
INSERT INTO seller_a_orders VALUES (1040, 31, 11, 1, '2026-02-06', 100, 6);
INSERT INTO seller_a_orders VALUES (1041, 29, 23, 2, '2026-02-10', NULL, 4);
INSERT INTO seller_a_orders VALUES (1042, 23, 10, 3, '2026-02-25', NULL, 6);
INSERT INTO seller_a_orders VALUES (1043, 34, 9, 1, '2026-03-03', NULL, 7);
INSERT INTO seller_a_orders VALUES (1044, 16, 25, 1, '2026-02-12', NULL, 4);
INSERT INTO seller_a_orders VALUES (1045, 2, 8, 1, '2026-02-09', NULL, 3);
INSERT INTO seller_a_orders VALUES (1046, 34, 10, 2, '2026-02-27', 250, 1);
INSERT INTO seller_a_orders VALUES (1047, 15, 7, 2, '2026-03-06', NULL, 2);
INSERT INTO seller_a_orders VALUES (1048, 4, 11, 3, '2026-02-26', NULL, 3);
INSERT INTO seller_a_orders VALUES (1049, 34, 28, 1, '2026-02-25', 150, 1);
INSERT INTO seller_a_orders VALUES (1050, 22, 13, 3, '2026-03-13', NULL, 1);
INSERT INTO seller_a_orders VALUES (1051, 23, 20, 1, '2026-02-28', 200, 6);
INSERT INTO seller_a_orders VALUES (1052, 19, 31, 1, '2026-03-12', NULL, 7);
INSERT INTO seller_a_orders VALUES (1053, 19, 15, 3, '2026-03-06', NULL, 0);
INSERT INTO seller_a_orders VALUES (1054, 26, 16, 2, '2026-02-02', NULL, 5);
INSERT INTO seller_a_orders VALUES (1055, 23, 18, 2, '2026-02-28', NULL, 5);
INSERT INTO seller_a_orders VALUES (1056, 34, 12, 2, '2026-02-19', NULL, 6);
INSERT INTO seller_a_orders VALUES (1057, 26, 28, 1, '2026-02-17', 200, 0);
INSERT INTO seller_a_orders VALUES (1058, 26, 1, 3, '2026-02-15', NULL, 7);
INSERT INTO seller_a_orders VALUES (1059, 15, 11, 2, '2026-02-25', 50, 3);
INSERT INTO seller_a_orders VALUES (1060, 36, 17, 1, '2026-02-09', NULL, 1);
INSERT INTO seller_a_orders VALUES (1061, 36, 23, 1, '2026-02-28', NULL, 6);
INSERT INTO seller_a_orders VALUES (1062, NULL, 28, 2, '2026-02-21', NULL, 2);
INSERT INTO seller_a_orders VALUES (1063, 25, 28, 1, '2026-02-06', NULL, 7);
INSERT INTO seller_a_orders VALUES (1064, 2, 7, 1, '2026-02-13', NULL, 5);
INSERT INTO seller_a_orders VALUES (1065, 28, 22, 3, '2026-03-05', NULL, 0);
INSERT INTO seller_a_orders VALUES (1066, 4, 1, 3, '2026-02-21', 250, 6);
INSERT INTO seller_a_orders VALUES (1067, 28, 9, 2, '2026-02-14', 150, 7);
INSERT INTO seller_a_orders VALUES (1068, 34, 16, 3, '2026-02-03', 50, 3);
INSERT INTO seller_a_orders VALUES (1069, 30, 31, 2, '2026-02-01', 150, 4);
INSERT INTO seller_a_orders VALUES (1070, 17, 16, 2, '2026-02-14', 50, 6);
INSERT INTO seller_a_orders VALUES (1071, 13, 24, 2, '2026-03-14', NULL, NULL);
INSERT INTO seller_a_orders VALUES (1072, 7, 12, 3, '2026-02-07', NULL, 3);
INSERT INTO seller_a_orders VALUES (1073, 21, 9, 3, '2026-02-10', 50, 5);
INSERT INTO seller_a_orders VALUES (1074, 32, 2, 3, '2026-03-11', NULL, 3);
INSERT INTO seller_a_orders VALUES (1075, 6, 8, 2, '2026-03-03', 200, 1);
INSERT INTO seller_a_orders VALUES (1076, 18, 19, 1, '2026-03-10', 200, 6);
INSERT INTO seller_a_orders VALUES (1077, 28, 17, 3, '2026-02-02', 150, 5);
INSERT INTO seller_a_orders VALUES (1078, 27, 26, 3, '2026-02-23', NULL, 2);
INSERT INTO seller_a_orders VALUES (1079, 14, 19, 1, '2026-03-07', NULL, 2);
INSERT INTO seller_a_orders VALUES (1080, 1, 11, 3, '2026-03-11', NULL, 3);
INSERT INTO seller_a_orders VALUES (1081, 3, 8, 1, '2026-02-15', NULL, 2);
INSERT INTO seller_a_orders VALUES (1082, 18, 20, 2, '2026-02-03', 200, 5);
INSERT INTO seller_a_orders VALUES (1083, 8, 11, 3, '2026-03-13', NULL, 6);
INSERT INTO seller_a_orders VALUES (1084, 23, 13, 2, '2026-03-13', NULL, NULL);
INSERT INTO seller_a_orders VALUES (1085, 36, 1, 3, '2026-03-03', NULL, 5);
INSERT INTO seller_a_orders VALUES (1086, 21, 29, 2, '2026-02-18', NULL, 6);
INSERT INTO seller_a_orders VALUES (1087, 30, 16, 1, '2026-02-15', NULL, 3);
INSERT INTO seller_a_orders VALUES (1088, 4, 20, 3, '2026-02-13', NULL, 7);
INSERT INTO seller_a_orders VALUES (1089, 30, 10, 3, '2026-02-06', 100, 6);
INSERT INTO seller_a_orders VALUES (1090, 34, 5, 3, '2026-02-25', NULL, 2);
INSERT INTO seller_a_orders VALUES (1091, 3, 1, 1, '2026-02-01', NULL, 1);
INSERT INTO seller_a_orders VALUES (1092, 9, 26, 2, '2026-03-01', 150, 0);
INSERT INTO seller_a_orders VALUES (1093, 32, 3, 3, '2026-03-11', 50, 4);
INSERT INTO seller_a_orders VALUES (1094, 2, 10, 2, '2026-03-07', NULL, 3);
INSERT INTO seller_a_orders VALUES (1095, 7, 3, 1, '2026-02-04', NULL, 1);
INSERT INTO seller_a_orders VALUES (1096, 11, 1, 1, '2026-02-16', NULL, 7);
INSERT INTO seller_a_orders VALUES (1097, 23, 29, 1, '2026-02-28', 100, 6);
INSERT INTO seller_a_orders VALUES (1098, 13, 2, 1, '2026-03-08', 50, 4);
INSERT INTO seller_a_orders VALUES (1099, NULL, 1, 1, '2026-02-12', NULL, 3);
INSERT INTO seller_a_orders VALUES (1100, 7, 1, 3, '2026-03-10', NULL, 6);
INSERT INTO seller_a_orders VALUES (1101, 23, 16, 3, '2026-03-06', 150, 7);
INSERT INTO seller_a_orders VALUES (1102, 16, 7, 1, '2026-02-08', NULL, 5);
INSERT INTO seller_a_orders VALUES (1103, 17, 29, 2, '2026-03-13', 150, NULL);
INSERT INTO seller_a_orders VALUES (1104, 22, 1, 3, '2026-02-05', NULL, 3);
INSERT INTO seller_a_orders VALUES (1105, 28, 1, 2, '2026-02-17', NULL, 7);
INSERT INTO seller_a_orders VALUES (1106, 3, 4, 2, '2026-02-02', 50, 1);
INSERT INTO seller_a_orders VALUES (1107, 4, 19, 2, '2026-02-05', NULL, 2);
INSERT INTO seller_a_orders VALUES (1108, 3, 15, 1, '2026-02-12', 200, 3);
INSERT INTO seller_a_orders VALUES (1109, 25, 4, 2, '2026-02-19', NULL, 1);
INSERT INTO seller_a_orders VALUES (1110, 30, 16, 3, '2026-03-05', NULL, 7);
INSERT INTO seller_a_orders VALUES (1111, 36, 7, 3, '2026-02-05', 200, 6);
INSERT INTO seller_a_orders VALUES (1112, 29, 17, 3, '2026-02-26', NULL, 7);
INSERT INTO seller_a_orders VALUES (1113, 6, 1, 1, '2026-02-01', NULL, 7);
INSERT INTO seller_a_orders VALUES (1114, 26, 1, 2, '2026-02-19', NULL, 7);
INSERT INTO seller_a_orders VALUES (1115, 24, 1, 1, '2026-02-11', 50, 6);
INSERT INTO seller_a_orders VALUES (1116, 4, 1, 1, '2026-03-12', 150, 2);
INSERT INTO seller_a_orders VALUES (1117, 31, 32, 1, '2026-03-05', 50, 5);
INSERT INTO seller_a_orders VALUES (1118, 34, 2, 1, '2026-03-13', NULL, NULL);
INSERT INTO seller_a_orders VALUES (1119, 23, 31, 2, '2026-02-20', NULL, 3);
INSERT INTO seller_a_orders VALUES (1120, 16, 1, 1, '2026-03-12', NULL, 3);
