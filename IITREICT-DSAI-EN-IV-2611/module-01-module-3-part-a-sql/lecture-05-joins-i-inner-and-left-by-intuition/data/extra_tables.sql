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