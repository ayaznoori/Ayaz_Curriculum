DROP TABLE IF EXISTS campus_snack_orders;
CREATE TABLE campus_snack_orders (
  order_id INTEGER PRIMARY KEY,
  snack_name TEXT NOT NULL,
  qty INTEGER NOT NULL,
  unit_price_rupees INTEGER NOT NULL,
  block_code TEXT NOT NULL,
  order_date TEXT NOT NULL,
  special_note TEXT,
  student_roll TEXT NOT NULL
);
INSERT INTO campus_snack_orders VALUES (1, 'samosa', 1, 25, 'BLOCK-C', '2025-12-03', 'standard', 'STU-02');
INSERT INTO campus_snack_orders VALUES (2, 'veg muffin', 8, 38, 'BLOCK-B', '2025-11-05', 'birthday tray', 'STU-03');
INSERT INTO campus_snack_orders VALUES (3, 'samosa', 2, 25, 'BLOCK-C', '2025-11-07', 'standard', 'STU-04');
INSERT INTO campus_snack_orders VALUES (4, 'filter coffee', 4, 20, 'BLOCK-C', '2025-11-09', 'standard', 'STU-05');
INSERT INTO campus_snack_orders VALUES (5, 'masala chai', 1, 15, 'BLOCK-A', '2025-11-11', 'standard', 'STU-06');
INSERT INTO campus_snack_orders VALUES (6, 'mango juice', 3, 40, 'BLOCK-A', '2025-11-13', 'standard', 'STU-07');
INSERT INTO campus_snack_orders VALUES (7, 'masala chai', 5, 15, 'BLOCK-A', '2025-11-15', 'extra hot', 'STU-08');
INSERT INTO campus_snack_orders VALUES (8, 'kachori', 4, 30, 'BLOCK-A', '2025-11-17', 'standard', 'STU-09');
INSERT INTO campus_snack_orders VALUES (9, 'namkeen mix', 4, 28, 'BLOCK-B', '2025-11-19', 'standard', 'STU-10');
INSERT INTO campus_snack_orders VALUES (10, 'veg sandwich', 4, 45, 'BLOCK-C', '2025-10-21', 'standard', 'STU-11');
INSERT INTO campus_snack_orders VALUES (11, 'namkeen mix', 4, 28, 'BLOCK-A', '2025-12-23', 'standard', 'STU-12');
INSERT INTO campus_snack_orders VALUES (12, 'masala chai', 4, 15, 'BLOCK-B', '2025-11-01', 'standard', 'STU-13');
INSERT INTO campus_snack_orders VALUES (13, 'filter coffee', 2, 20, 'BLOCK-A', '2025-11-03', 'standard', 'STU-14');
INSERT INTO campus_snack_orders VALUES (14, 'namkeen mix', 2, 28, 'BLOCK-B', '2025-11-05', NULL, 'STU-15');
INSERT INTO campus_snack_orders VALUES (15, 'samosa', 1, 25, 'BLOCK-B', '2025-11-07', 'standard', 'STU-16');
INSERT INTO campus_snack_orders VALUES (16, 'veg sandwich', 5, 45, 'BLOCK-A', '2025-11-09', 'no onion', 'STU-17');
INSERT INTO campus_snack_orders VALUES (17, 'masala chai', 4, 15, 'BLOCK-A', '2025-11-11', 'standard', 'STU-18');
INSERT INTO campus_snack_orders VALUES (18, 'mango juice', 2, 40, 'BLOCK-C', '2025-11-13', 'standard', 'STU-19');
INSERT INTO campus_snack_orders VALUES (19, 'kachori', 3, 30, 'BLOCK-B', '2025-11-15', 'standard', 'STU-20');
INSERT INTO campus_snack_orders VALUES (20, 'filter coffee', 1, 20, 'BLOCK-A', '2025-10-17', 'standard', 'STU-21');
INSERT INTO campus_snack_orders VALUES (21, 'masala chai', 2, 15, 'BLOCK-C', '2025-12-19', 'standard', 'STU-22');
INSERT INTO campus_snack_orders VALUES (22, 'samosa', 2, 25, 'BLOCK-A', '2025-11-21', 'study night', 'STU-23');
INSERT INTO campus_snack_orders VALUES (23, 'veg sandwich', 3, 45, 'BLOCK-C', '2025-11-23', 'standard', 'STU-24');
INSERT INTO campus_snack_orders VALUES (24, 'masala chai', 3, 15, 'BLOCK-A', '2025-11-01', 'standard', 'STU-01');
INSERT INTO campus_snack_orders VALUES (25, 'namkeen mix', 1, 28, 'BLOCK-C', '2025-11-03', 'standard', 'STU-02');
INSERT INTO campus_snack_orders VALUES (26, 'mango juice', 5, 40, 'BLOCK-B', '2025-11-05', 'standard', 'STU-03');
INSERT INTO campus_snack_orders VALUES (27, 'samosa', 5, 25, 'BLOCK-C', '2025-11-07', 'standard', 'STU-04');
INSERT INTO campus_snack_orders VALUES (28, 'butter cookie', 5, 12, 'BLOCK-A', '2025-11-09', NULL, 'STU-05');
INSERT INTO campus_snack_orders VALUES (29, 'filter coffee', 4, 20, 'BLOCK-A', '2025-11-11', 'standard', 'STU-06');
INSERT INTO campus_snack_orders VALUES (30, 'masala chai', 1, 15, 'BLOCK-B', '2025-10-13', 'standard', 'STU-07');
INSERT INTO campus_snack_orders VALUES (31, 'veg muffin', 2, 38, 'BLOCK-A', '2025-12-15', 'standard', 'STU-08');
INSERT INTO campus_snack_orders VALUES (32, 'namkeen mix', 3, 28, 'BLOCK-C', '2025-11-17', 'standard', 'STU-09');
INSERT INTO campus_snack_orders VALUES (33, 'vada pav', 1, 35, 'BLOCK-B', '2025-11-19', 'standard', 'STU-10');
INSERT INTO campus_snack_orders VALUES (34, 'masala chai', 5, 15, 'BLOCK-A', '2025-11-21', 'jain prep', 'STU-11');
INSERT INTO campus_snack_orders VALUES (35, 'butter cookie', 4, 12, 'BLOCK-A', '2025-11-23', 'standard', 'STU-12');
INSERT INTO campus_snack_orders VALUES (36, 'kachori', 1, 30, 'BLOCK-B', '2025-11-01', 'standard', 'STU-13');
INSERT INTO campus_snack_orders VALUES (37, 'filter coffee', 4, 20, 'BLOCK-C', '2025-11-03', 'standard', 'STU-14');
INSERT INTO campus_snack_orders VALUES (38, 'samosa', 3, 25, 'BLOCK-C', '2025-11-05', 'standard', 'STU-15');
INSERT INTO campus_snack_orders VALUES (39, 'masala chai', 2, 15, 'BLOCK-C', '2025-11-07', 'standard', 'STU-16');
INSERT INTO campus_snack_orders VALUES (40, 'butter cookie', 1, 12, 'BLOCK-C', '2025-10-09', 'standard', 'STU-17');
INSERT INTO campus_snack_orders VALUES (41, 'veg sandwich', 5, 45, 'BLOCK-B', '2025-12-11', 'standard', 'STU-18');
INSERT INTO campus_snack_orders VALUES (42, 'kachori', 3, 30, 'BLOCK-A', '2025-11-13', 'standard', 'STU-19');
INSERT INTO campus_snack_orders VALUES (43, 'mango juice', 1, 40, 'BLOCK-C', '2025-11-15', 'standard', 'STU-20');
INSERT INTO campus_snack_orders VALUES (44, 'butter cookie', 4, 12, 'BLOCK-A', '2025-11-17', 'standard', 'STU-21');
INSERT INTO campus_snack_orders VALUES (45, 'filter coffee', 5, 20, 'BLOCK-C', '2025-11-19', 'standard', 'STU-22');
INSERT INTO campus_snack_orders VALUES (46, 'veg sandwich', 4, 45, 'BLOCK-C', '2025-11-21', 'standard', 'STU-23');
INSERT INTO campus_snack_orders VALUES (47, 'masala chai', 1, 15, 'BLOCK-A', '2025-11-23', 'standard', 'STU-24');
INSERT INTO campus_snack_orders VALUES (48, 'butter cookie', 2, 12, 'BLOCK-C', '2025-11-01', 'standard', 'STU-01');
INSERT INTO campus_snack_orders VALUES (49, 'mango juice', 2, 40, 'BLOCK-A', '2025-11-03', 'standard', 'STU-02');
INSERT INTO campus_snack_orders VALUES (50, 'kachori', 4, 30, 'BLOCK-A', '2025-10-05', 'block captain', 'STU-03');
INSERT INTO campus_snack_orders VALUES (51, 'butter cookie', 3, 12, 'BLOCK-A', '2025-12-07', 'standard', 'STU-04');
INSERT INTO campus_snack_orders VALUES (52, 'namkeen mix', 2, 28, 'BLOCK-A', '2025-11-09', 'standard', 'STU-05');
INSERT INTO campus_snack_orders VALUES (53, 'vada pav', 2, 35, 'BLOCK-B', '2025-11-11', 'standard', 'STU-06');
INSERT INTO campus_snack_orders VALUES (54, 'veg sandwich', 4, 45, 'BLOCK-B', '2025-11-13', 'standard', 'STU-07');
INSERT INTO campus_snack_orders VALUES (55, 'masala chai', 3, 15, 'BLOCK-B', '2025-11-15', NULL, 'STU-08');
INSERT INTO campus_snack_orders VALUES (56, 'samosa', 1, 25, 'BLOCK-A', '2025-11-17', 'standard', 'STU-09');
INSERT INTO campus_snack_orders VALUES (57, 'namkeen mix', 5, 28, 'BLOCK-C', '2025-11-19', 'standard', 'STU-10');
INSERT INTO campus_snack_orders VALUES (58, 'kachori', 1, 30, 'BLOCK-C', '2025-11-21', 'standard', 'STU-11');
INSERT INTO campus_snack_orders VALUES (59, 'kachori', 3, 30, 'BLOCK-C', '2025-11-23', 'standard', 'STU-12');
INSERT INTO campus_snack_orders VALUES (60, 'veg muffin', 2, 38, 'BLOCK-C', '2025-10-01', 'standard', 'STU-13');
INSERT INTO campus_snack_orders VALUES (61, 'mango juice', 5, 40, 'BLOCK-A', '2025-12-03', 'standard', 'STU-14');
INSERT INTO campus_snack_orders VALUES (62, 'mango juice', 4, 40, 'BLOCK-A', '2025-11-05', 'standard', 'STU-15');
INSERT INTO campus_snack_orders VALUES (63, 'vada pav', 5, 35, 'BLOCK-C', '2025-11-07', 'standard', 'STU-16');
INSERT INTO campus_snack_orders VALUES (64, 'masala chai', 5, 15, 'BLOCK-A', '2025-11-09', 'standard', 'STU-17');
INSERT INTO campus_snack_orders VALUES (65, 'mango juice', 5, 40, 'BLOCK-B', '2025-11-11', 'standard', 'STU-18');
INSERT INTO campus_snack_orders VALUES (66, 'samosa', 3, 25, 'BLOCK-A', '2025-11-13', 'standard', 'STU-19');
INSERT INTO campus_snack_orders VALUES (67, 'masala chai', 3, 15, 'BLOCK-B', '2025-11-15', NULL, 'STU-20');
INSERT INTO campus_snack_orders VALUES (68, 'namkeen mix', 5, 28, 'BLOCK-B', '2025-11-17', 'standard', 'STU-21');
INSERT INTO campus_snack_orders VALUES (69, 'butter cookie', 5, 12, 'BLOCK-C', '2025-11-19', 'standard', 'STU-22');
INSERT INTO campus_snack_orders VALUES (70, 'kachori', 3, 30, 'BLOCK-B', '2025-10-21', 'standard', 'STU-23');
INSERT INTO campus_snack_orders VALUES (71, 'kachori', 2, 30, 'BLOCK-B', '2025-12-23', 'late batch', 'STU-24');
INSERT INTO campus_snack_orders VALUES (72, 'filter coffee', 2, 20, 'BLOCK-C', '2025-11-01', 'standard', 'STU-01');
INSERT INTO campus_snack_orders VALUES (73, 'kachori', 1, 30, 'BLOCK-C', '2025-11-03', 'standard', 'STU-02');
INSERT INTO campus_snack_orders VALUES (74, 'kachori', 2, 30, 'BLOCK-B', '2025-11-05', 'standard', 'STU-03');
INSERT INTO campus_snack_orders VALUES (75, 'mango juice', 1, 40, 'BLOCK-B', '2025-11-07', 'standard', 'STU-04');
INSERT INTO campus_snack_orders VALUES (76, 'filter coffee', 2, 20, 'BLOCK-A', '2025-11-09', 'standard', 'STU-05');
INSERT INTO campus_snack_orders VALUES (77, 'veg sandwich', 4, 45, 'BLOCK-A', '2025-11-11', 'standard', 'STU-06');
INSERT INTO campus_snack_orders VALUES (78, 'samosa', 3, 25, 'BLOCK-A', '2025-11-13', 'standard', 'STU-07');
INSERT INTO campus_snack_orders VALUES (79, 'mango juice', 4, 40, 'BLOCK-C', '2025-11-15', 'standard', 'STU-08');
INSERT INTO campus_snack_orders VALUES (80, 'masala chai', 1, 15, 'BLOCK-A', '2025-10-17', 'standard', 'STU-09');
INSERT INTO campus_snack_orders VALUES (81, 'filter coffee', 5, 20, 'BLOCK-C', '2025-12-19', 'standard', 'STU-10');
INSERT INTO campus_snack_orders VALUES (82, 'mango juice', 2, 40, 'BLOCK-A', '2025-11-21', 'standard', 'STU-11');
INSERT INTO campus_snack_orders VALUES (83, 'namkeen mix', 2, 28, 'BLOCK-B', '2025-11-23', 'standard', 'STU-12');
INSERT INTO campus_snack_orders VALUES (84, 'kachori', 4, 30, 'BLOCK-B', '2025-11-01', 'standard', 'STU-13');
INSERT INTO campus_snack_orders VALUES (85, 'masala chai', 5, 15, 'BLOCK-A', '2025-11-03', 'standard', 'STU-14');
INSERT INTO campus_snack_orders VALUES (86, 'filter coffee', 2, 20, 'BLOCK-B', '2025-11-05', 'standard', 'STU-15');
INSERT INTO campus_snack_orders VALUES (87, 'kachori', 3, 30, 'BLOCK-A', '2025-11-07', 'standard', 'STU-16');
INSERT INTO campus_snack_orders VALUES (88, 'masala chai', 3, 15, 'BLOCK-B', '2025-11-09', NULL, 'STU-17');
INSERT INTO campus_snack_orders VALUES (89, 'veg sandwich', 4, 45, 'BLOCK-A', '2025-11-11', 'standard', 'STU-18');
INSERT INTO campus_snack_orders VALUES (90, 'filter coffee', 2, 20, 'BLOCK-C', '2025-10-13', 'standard', 'STU-19');
INSERT INTO campus_snack_orders VALUES (91, 'vada pav', 2, 35, 'BLOCK-A', '2025-12-15', 'standard', 'STU-20');
INSERT INTO campus_snack_orders VALUES (92, 'veg sandwich', 5, 45, 'BLOCK-B', '2025-11-17', 'standard', 'STU-21');
INSERT INTO campus_snack_orders VALUES (93, 'mango juice', 1, 40, 'BLOCK-B', '2025-11-19', 'standard', 'STU-22');
INSERT INTO campus_snack_orders VALUES (94, 'vada pav', 2, 35, 'BLOCK-A', '2025-11-21', 'standard', 'STU-23');
INSERT INTO campus_snack_orders VALUES (95, 'masala chai', 5, 15, 'BLOCK-B', '2025-11-23', 'standard', 'STU-24');
INSERT INTO campus_snack_orders VALUES (96, 'namkeen mix', 1, 28, 'BLOCK-B', '2025-11-01', 'standard', 'STU-01');
INSERT INTO campus_snack_orders VALUES (97, 'butter cookie', 4, 12, 'BLOCK-C', '2025-11-03', 'standard', 'STU-02');
INSERT INTO campus_snack_orders VALUES (98, 'namkeen mix', 5, 28, 'BLOCK-B', '2025-11-05', 'standard', 'STU-03');
INSERT INTO campus_snack_orders VALUES (99, 'samosa', 2, 25, 'BLOCK-C', '2025-11-07', 'festival pack', 'STU-04');
INSERT INTO campus_snack_orders VALUES (100, 'masala chai', 2, 15, 'BLOCK-A', '2025-10-09', 'standard', 'STU-05');
INSERT INTO campus_snack_orders VALUES (101, 'veg muffin', 3, 38, 'BLOCK-C', '2025-12-11', NULL, 'STU-06');
INSERT INTO campus_snack_orders VALUES (102, 'filter coffee', 1, 20, 'BLOCK-B', '2025-11-13', 'standard', 'STU-07');
INSERT INTO campus_snack_orders VALUES (103, 'butter cookie', 3, 12, 'BLOCK-B', '2025-11-15', 'standard', 'STU-08');
INSERT INTO campus_snack_orders VALUES (104, 'mango juice', 1, 40, 'BLOCK-A', '2025-11-17', 'standard', 'STU-09');
INSERT INTO campus_snack_orders VALUES (105, 'veg muffin', 4, 38, 'BLOCK-B', '2025-11-19', 'standard', 'STU-10');
INSERT INTO campus_snack_orders VALUES (106, 'butter cookie', 1, 12, 'BLOCK-C', '2025-11-21', 'standard', 'STU-11');
INSERT INTO campus_snack_orders VALUES (107, 'kachori', 2, 30, 'BLOCK-B', '2025-11-23', 'standard', 'STU-12');
INSERT INTO campus_snack_orders VALUES (108, 'veg sandwich', 4, 45, 'BLOCK-B', '2025-11-01', 'standard', 'STU-13');
INSERT INTO campus_snack_orders VALUES (109, 'filter coffee', 4, 20, 'BLOCK-C', '2025-11-03', 'standard', 'STU-14');
INSERT INTO campus_snack_orders VALUES (110, 'namkeen mix', 5, 28, 'BLOCK-B', '2025-10-05', NULL, 'STU-15');
INSERT INTO campus_snack_orders VALUES (111, 'samosa', 5, 25, 'BLOCK-C', '2025-12-07', 'standard', 'STU-16');
INSERT INTO campus_snack_orders VALUES (112, 'mango juice', 4, 40, 'BLOCK-C', '2025-11-09', 'standard', 'STU-17');
INSERT INTO campus_snack_orders VALUES (113, 'vada pav', 3, 35, 'BLOCK-C', '2025-11-11', 'standard', 'STU-18');
INSERT INTO campus_snack_orders VALUES (114, 'namkeen mix', 3, 28, 'BLOCK-A', '2025-11-13', 'standard', 'STU-19');
INSERT INTO campus_snack_orders VALUES (115, 'namkeen mix', 1, 28, 'BLOCK-C', '2025-11-15', NULL, 'STU-20');
INSERT INTO campus_snack_orders VALUES (116, 'kachori', 2, 30, 'BLOCK-B', '2025-11-17', 'standard', 'STU-21');
INSERT INTO campus_snack_orders VALUES (117, 'kachori', 4, 30, 'BLOCK-B', '2025-11-19', 'standard', 'STU-22');
INSERT INTO campus_snack_orders VALUES (118, 'kachori', 3, 30, 'BLOCK-B', '2025-11-21', 'standard', 'STU-23');
INSERT INTO campus_snack_orders VALUES (119, 'veg sandwich', 2, 45, 'BLOCK-B', '2025-11-23', 'standard', 'STU-24');
INSERT INTO campus_snack_orders VALUES (120, 'namkeen mix', 3, 28, 'BLOCK-A', '2025-10-01', 'standard', 'STU-01');
DROP TABLE IF EXISTS campus_snack_menu;
CREATE TABLE campus_snack_menu (
  snack_name TEXT PRIMARY KEY,
  food_group TEXT NOT NULL,
  shelf_label TEXT NOT NULL
);
INSERT INTO campus_snack_menu VALUES ('butter cookie', 'bakery', 'A1');
INSERT INTO campus_snack_menu VALUES ('filter coffee', 'drink', 'D2');
INSERT INTO campus_snack_menu VALUES ('gulab jamun', 'sweet', 'S1');
INSERT INTO campus_snack_menu VALUES ('kachori', 'savoury', 'B3');
INSERT INTO campus_snack_menu VALUES ('mango juice', 'drink', 'D1');
INSERT INTO campus_snack_menu VALUES ('masala chai', 'drink', 'D3');
INSERT INTO campus_snack_menu VALUES ('namkeen mix', 'savoury', 'B1');
INSERT INTO campus_snack_menu VALUES ('samosa', 'savoury', 'B2');
INSERT INTO campus_snack_menu VALUES ('vada pav', 'savoury', 'B4');
INSERT INTO campus_snack_menu VALUES ('veg sandwich', 'savoury', 'B5');
-- veg muffin is sold but not yet on the printed menu card (five orders still use the name)
INSERT INTO campus_snack_menu VALUES ('lassi', 'drink', 'D4');

DROP TABLE IF EXISTS campus_hostel_blocks;
CREATE TABLE campus_hostel_blocks (
  block_code TEXT PRIMARY KEY,
  captain_name TEXT NOT NULL,
  wing_label TEXT NOT NULL
);
INSERT INTO campus_hostel_blocks VALUES ('BLOCK-A', 'Riya Mehta', 'North wing');
INSERT INTO campus_hostel_blocks VALUES ('BLOCK-B', 'Arjun Patel', 'East wing');
INSERT INTO campus_hostel_blocks VALUES ('BLOCK-C', 'Sana Khan', 'South wing');
INSERT INTO campus_hostel_blocks VALUES ('BLOCK-D', 'Dev Joshi', 'West wing');

DROP TABLE IF EXISTS campus_snack_tags;
CREATE TABLE campus_snack_tags (
  snack_name TEXT NOT NULL,
  tag_label TEXT NOT NULL,
  PRIMARY KEY (snack_name, tag_label)
);
INSERT INTO campus_snack_tags VALUES ('samosa', 'fried');
INSERT INTO campus_snack_tags VALUES ('samosa', 'spicy');
INSERT INTO campus_snack_tags VALUES ('masala chai', 'hot');
INSERT INTO campus_snack_tags VALUES ('masala chai', 'veg');
INSERT INTO campus_snack_tags VALUES ('veg muffin', 'bakery');
INSERT INTO campus_snack_tags VALUES ('veg muffin', 'sweet');
