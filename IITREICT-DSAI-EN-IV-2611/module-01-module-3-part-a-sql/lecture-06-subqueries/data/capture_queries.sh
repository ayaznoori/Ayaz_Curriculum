#!/bin/bash
set -e
DB="/tmp/campus_snack_sub.db"
SQL="$(dirname "$0")/campus_snack_analytics.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }
q avg_price "SELECT ROUND(AVG(unit_price_rupees), 2) AS avg_unit_price FROM campus_snack_orders;"
q where_avg "SELECT order_id, snack_name, unit_price_rupees FROM campus_snack_orders WHERE unit_price_rupees > (SELECT AVG(unit_price_rupees) FROM campus_snack_orders) ORDER BY unit_price_rupees DESC, order_id LIMIT 5;"
q select_scalar "SELECT o.order_id, o.snack_name, (SELECT food_group FROM campus_snack_menu m WHERE m.snack_name = o.snack_name) AS food_group FROM campus_snack_orders AS o WHERE o.order_id <= 4 ORDER BY o.order_id;"
q uncorr "SELECT AVG(qty) AS table_avg_qty FROM campus_snack_orders;"
q correlated "SELECT o.order_id, o.block_code, o.qty FROM campus_snack_orders AS o WHERE o.qty > (SELECT AVG(o2.qty) FROM campus_snack_orders AS o2 WHERE o2.block_code = o.block_code) ORDER BY o.order_id LIMIT 6;"
q spend_avg "SELECT student_roll, SUM(qty * unit_price_rupees) AS spend FROM campus_snack_orders GROUP BY student_roll HAVING spend > (SELECT AVG(t) FROM (SELECT SUM(qty * unit_price_rupees) AS t FROM campus_snack_orders GROUP BY student_roll)) ORDER BY spend DESC, student_roll LIMIT 6;"
q above_avg_lines "SELECT COUNT(*) AS above_avg_lines FROM campus_snack_orders AS o WHERE o.qty * o.unit_price_rupees > (SELECT AVG(o2.qty * o2.unit_price_rupees) FROM campus_snack_orders AS o2);"