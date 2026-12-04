#!/bin/bash
set -e
DB="/tmp/campus_snack_cte.db"
SQL="$(dirname "$0")/campus_snack_analytics.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }
q nested "SELECT COUNT(*) AS above_avg FROM campus_snack_orders o WHERE o.qty * o.unit_price_rupees > (SELECT AVG(qty * unit_price_rupees) FROM campus_snack_orders);"
q with_one "WITH avg_line AS (SELECT AVG(qty * unit_price_rupees) AS avg_rupees FROM campus_snack_orders) SELECT COUNT(*) AS above_avg FROM campus_snack_orders o, avg_line WHERE o.qty * o.unit_price_rupees > avg_line.avg_rupees;"
q chain "WITH revenue AS (SELECT snack_name, SUM(qty*unit_price_rupees) AS rev FROM campus_snack_orders GROUP BY snack_name), big AS (SELECT snack_name, rev FROM revenue WHERE rev >= 400) SELECT snack_name, rev FROM big ORDER BY rev DESC, snack_name LIMIT 5;"
q stepwise "WITH line AS (SELECT order_id, snack_name, qty, unit_price_rupees, qty*unit_price_rupees AS line_rupees FROM campus_snack_orders), tagged AS (SELECT l.snack_name, l.line_rupees, m.food_group FROM line l INNER JOIN campus_snack_menu m ON m.snack_name = l.snack_name) SELECT food_group, ROUND(AVG(line_rupees), 1) AS avg_line FROM tagged GROUP BY food_group ORDER BY avg_line DESC;"