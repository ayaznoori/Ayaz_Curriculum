#!/bin/bash
set -e
DB="/tmp/campus_snack_join.db"
SQL="$(dirname "$0")/campus_snack_joins.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }
q table_counts "SELECT 'orders' AS tbl, COUNT(*) AS rows FROM campus_snack_orders UNION ALL SELECT 'menu', COUNT(*) FROM campus_snack_menu UNION ALL SELECT 'blocks', COUNT(*) FROM campus_hostel_blocks;"
q inner_five "SELECT o.order_id, o.snack_name, m.food_group, m.shelf_label FROM campus_snack_orders AS o INNER JOIN campus_snack_menu AS m ON m.snack_name = o.snack_name WHERE o.order_id <= 5 ORDER BY o.order_id;"
q inner_count "SELECT COUNT(*) AS matched_rows FROM campus_snack_orders AS o INNER JOIN campus_snack_menu AS m ON m.snack_name = o.snack_name;"
q left_menu "SELECT m.snack_name, m.food_group, COUNT(o.order_id) AS order_rows FROM campus_snack_menu AS m LEFT JOIN campus_snack_orders AS o ON o.snack_name = m.snack_name GROUP BY m.snack_name, m.food_group ORDER BY order_rows, m.snack_name;"
q left_blocks "SELECT b.block_code, b.captain_name, COUNT(o.order_id) AS order_rows FROM campus_hostel_blocks AS b LEFT JOIN campus_snack_orders AS o ON o.block_code = b.block_code GROUP BY b.block_code, b.captain_name ORDER BY b.block_code;"
q fanout_count "SELECT COUNT(*) AS joined_rows FROM campus_snack_orders AS o INNER JOIN campus_snack_tags AS t ON t.snack_name = o.snack_name;"
q revenue_group "SELECT m.food_group, SUM(o.qty * o.unit_price_rupees) AS revenue FROM campus_snack_orders AS o INNER JOIN campus_snack_menu AS m ON m.snack_name = o.snack_name WHERE o.order_date >= '2025-11-10' GROUP BY m.food_group ORDER BY revenue DESC;"
q orphan_menu "SELECT m.snack_name, m.food_group FROM campus_snack_menu AS m LEFT JOIN campus_snack_orders AS o ON o.snack_name = m.snack_name WHERE o.order_id IS NULL ORDER BY m.snack_name;"
q closing_inner "SELECT COUNT(*) AS rows_after_inner FROM campus_snack_orders AS o INNER JOIN campus_snack_menu AS m ON m.snack_name = o.snack_name;"