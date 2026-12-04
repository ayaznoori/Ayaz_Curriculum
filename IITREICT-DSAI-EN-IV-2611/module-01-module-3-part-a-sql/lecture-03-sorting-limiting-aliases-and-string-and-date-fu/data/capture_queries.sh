#!/bin/bash
set -e
DB="/tmp/campus_snack_sort.db"
SQL="$(dirname "$0")/campus_snack_orders.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }
q order_limit "SELECT order_id, snack_name, qty FROM campus_snack_orders ORDER BY qty DESC, order_id LIMIT 8;"
q alias "SELECT snack_name AS item, qty AS pieces, unit_price_rupees AS rupees FROM campus_snack_orders AS o WHERE o.order_id <= 4 ORDER BY o.order_id;"
q upper "SELECT order_id, UPPER(snack_name) AS snack_upper FROM campus_snack_orders ORDER BY order_id LIMIT 5;"
q length "SELECT snack_name, LENGTH(snack_name) AS name_len FROM campus_snack_orders WHERE order_id IN (4,5,8) ORDER BY order_id;"
q substr "SELECT order_id, snack_name, SUBSTR(snack_name,1,3) AS short_tag FROM campus_snack_orders ORDER BY order_id LIMIT 6;"
q recent "SELECT COUNT(*) AS orders_since_nov_10 FROM campus_snack_orders WHERE order_date >= '2025-11-10';"
q date_parts "SELECT order_id, order_date, strftime('%Y',order_date) AS yr, strftime('%m',order_date) AS mo FROM campus_snack_orders WHERE order_id IN (1,60,120) ORDER BY order_id;"
q last_window "SELECT order_id, snack_name, order_date FROM campus_snack_orders WHERE order_date BETWEEN '2025-11-17' AND '2025-11-23' ORDER BY order_date DESC, order_id LIMIT 8;"