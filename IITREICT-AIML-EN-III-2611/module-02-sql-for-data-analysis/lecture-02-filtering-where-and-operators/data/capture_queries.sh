#!/bin/bash
set -e
DB="/tmp/campus_snack_where.db"
SQL="$(dirname "$0")/campus_snack_orders.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }
q block_a "SELECT order_id, snack_name, qty, block_code FROM campus_snack_orders WHERE block_code = 'BLOCK-A' ORDER BY order_id LIMIT 6;"
q qty_ge4 "SELECT COUNT(*) AS big_orders FROM campus_snack_orders WHERE qty >= 4;"
q in_snacks "SELECT order_id, snack_name, qty FROM campus_snack_orders WHERE snack_name IN ('samosa', 'veg muffin') ORDER BY order_id LIMIT 6;"
q between_price "SELECT order_id, snack_name, unit_price_rupees FROM campus_snack_orders WHERE unit_price_rupees BETWEEN 20 AND 35 ORDER BY order_id, order_id LIMIT 6;"
q like_chai "SELECT order_id, snack_name FROM campus_snack_orders WHERE snack_name LIKE '%chai%' ORDER BY order_id LIMIT 5;"
q is_null_note "SELECT order_id, snack_name, special_note FROM campus_snack_orders WHERE special_note IS NULL ORDER BY order_id LIMIT 6;"
q and_or "SELECT COUNT(*) AS evening_chai FROM campus_snack_orders WHERE block_code = 'BLOCK-A' AND snack_name LIKE '%chai%' AND qty >= 2;"
q not_block_c "SELECT order_id, block_code, snack_name FROM campus_snack_orders WHERE NOT block_code = 'BLOCK-C' ORDER BY order_id LIMIT 5;"
q segment "SELECT order_id, snack_name, qty, qty * unit_price_rupees AS line_total FROM campus_snack_orders WHERE block_code IN ('BLOCK-A','BLOCK-B') AND unit_price_rupees >= 30 AND qty >= 3 ORDER BY line_total DESC, order_id LIMIT 6;"
q null_count "SELECT COUNT(*) AS rows_without_note FROM campus_snack_orders WHERE special_note IS NULL;"
q closing "SELECT order_id, snack_name, qty, block_code FROM campus_snack_orders WHERE block_code = 'BLOCK-A' AND snack_name = 'veg muffin' ORDER BY order_id;"