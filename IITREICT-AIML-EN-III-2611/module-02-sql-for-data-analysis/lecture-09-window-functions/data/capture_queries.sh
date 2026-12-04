#!/bin/bash
set -e
DB="/tmp/campus_snack_window.db"
SQL="$(dirname "$0")/campus_snack_joins.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }

q group_count "SELECT COUNT(*) AS grouped_rows FROM (SELECT block_code FROM campus_snack_orders GROUP BY block_code);"
q window_detail "SELECT order_id, block_code, SUM(qty * unit_price_rupees) OVER (PARTITION BY block_code) AS block_rev FROM campus_snack_orders ORDER BY order_id LIMIT 4;"
q rank_a "SELECT order_id, qty * unit_price_rupees AS line_rupees, ROW_NUMBER() OVER (PARTITION BY block_code ORDER BY qty * unit_price_rupees DESC, order_id) AS rn, RANK() OVER (PARTITION BY block_code ORDER BY qty * unit_price_rupees DESC, order_id) AS rk FROM campus_snack_orders WHERE block_code = 'BLOCK-A' ORDER BY rn, order_id LIMIT 6;"
q top_line "SELECT block_code, order_id, line_rupees FROM (SELECT block_code, order_id, qty * unit_price_rupees AS line_rupees, ROW_NUMBER() OVER (PARTITION BY block_code ORDER BY qty * unit_price_rupees DESC, order_id) AS rn FROM campus_snack_orders) WHERE rn = 1 ORDER BY block_code;"
q running "SELECT order_date, day_rev, SUM(day_rev) OVER (ORDER BY order_date ROWS UNBOUNDED PRECEDING) AS run_rev FROM (SELECT order_date, SUM(qty * unit_price_rupees) AS day_rev FROM campus_snack_orders GROUP BY order_date) ORDER BY order_date LIMIT 6;"
q mov3 "SELECT order_date, day_rev, ROUND(AVG(day_rev) OVER (ORDER BY order_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS mov3 FROM (SELECT order_date, SUM(qty * unit_price_rupees) AS day_rev FROM campus_snack_orders GROUP BY order_date) ORDER BY order_date LIMIT 6;"
q top_cat "WITH snack_rev AS (SELECT m.food_group, o.snack_name, SUM(o.qty * o.unit_price_rupees) AS rev FROM campus_snack_orders o INNER JOIN campus_snack_menu m ON o.snack_name = m.snack_name GROUP BY m.food_group, o.snack_name) SELECT food_group, snack_name, rev FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY food_group ORDER BY rev DESC, snack_name) AS rn FROM snack_rev) WHERE rn = 1 ORDER BY food_group;"