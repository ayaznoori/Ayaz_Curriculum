#!/bin/bash
set -e
DB="/tmp/campus_snack_agg.db"
SQL="$(dirname "$0")/campus_snack_orders.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }
q agg_all "SELECT COUNT(*) AS orders, SUM(qty) AS pieces, ROUND(AVG(qty),2) AS avg_qty, MIN(unit_price_rupees) AS min_price, MAX(unit_price_rupees) AS max_price FROM campus_snack_orders;"
q group_snack "SELECT snack_name, COUNT(*) AS order_rows, SUM(qty) AS total_pieces FROM campus_snack_orders GROUP BY snack_name ORDER BY total_pieces DESC, snack_name LIMIT 6;"
q group_block "SELECT block_code, SUM(qty * unit_price_rupees) AS block_revenue FROM campus_snack_orders GROUP BY block_code ORDER BY block_revenue DESC;"
q where_before "SELECT snack_name, SUM(qty) AS pieces FROM campus_snack_orders WHERE unit_price_rupees >= 25 GROUP BY snack_name ORDER BY pieces DESC LIMIT 5;"
q having_rev "SELECT snack_name, SUM(qty * unit_price_rupees) AS revenue FROM campus_snack_orders GROUP BY snack_name HAVING revenue >= 400 ORDER BY revenue DESC, snack_name;"
q where_vs "SELECT block_code, COUNT(*) AS cnt FROM campus_snack_orders WHERE qty >= 3 GROUP BY block_code HAVING cnt >= 10 ORDER BY block_code;"
q interpret "SELECT block_code, AVG(qty) AS avg_qty FROM campus_snack_orders GROUP BY block_code ORDER BY block_code;"
q closing_agg "SELECT snack_name, SUM(qty * unit_price_rupees) AS revenue FROM campus_snack_orders GROUP BY snack_name ORDER BY revenue DESC, snack_name LIMIT 5;"