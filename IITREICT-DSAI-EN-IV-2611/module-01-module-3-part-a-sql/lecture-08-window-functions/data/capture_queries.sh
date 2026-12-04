#!/bin/bash
set -e
DB="/tmp/campus_snack_win.db"
SQL="$(dirname "$0")/campus_snack_analytics.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }
q gb "SELECT m.food_group, SUM(o.qty*o.unit_price_rupees) AS grp_rev FROM campus_snack_orders o INNER JOIN campus_snack_menu m ON m.snack_name=o.snack_name WHERE m.food_group IN ('drink','savoury') GROUP BY m.food_group ORDER BY m.food_group;"
q over "SELECT o.order_id, m.food_group, o.qty*o.unit_price_rupees AS line_rupees, SUM(o.qty*o.unit_price_rupees) OVER (PARTITION BY m.food_group) AS grp_total FROM campus_snack_orders o INNER JOIN campus_snack_menu m ON m.snack_name=o.snack_name WHERE m.food_group IN ('drink','savoury') AND o.order_id <= 7 ORDER BY m.food_group, o.order_id;"
q top2 "WITH ranked AS (SELECT o.order_id, m.food_group, o.snack_name, o.qty*o.unit_price_rupees AS line_rupees, ROW_NUMBER() OVER (PARTITION BY m.food_group ORDER BY o.qty*o.unit_price_rupees DESC, o.order_id) AS rn FROM campus_snack_orders o INNER JOIN campus_snack_menu m ON m.snack_name=o.snack_name) SELECT food_group, snack_name, line_rupees, rn FROM ranked WHERE rn <= 2 ORDER BY food_group, rn;"
q running "SELECT order_id, order_date, qty*unit_price_rupees AS line_rupees, SUM(qty*unit_price_rupees) OVER (ORDER BY order_date, order_id) AS running_total FROM campus_snack_orders WHERE student_roll='STU-03' ORDER BY order_date, order_id;"
q cohort "WITH first_month AS (SELECT student_roll, MIN(strftime('%Y-%m', order_date)) AS cohort_month FROM campus_snack_orders GROUP BY student_roll), tagged AS (SELECT o.student_roll, strftime('%Y-%m', o.order_date) AS order_month, f.cohort_month FROM campus_snack_orders o JOIN first_month f ON f.student_roll = o.student_roll) SELECT cohort_month, order_month, COUNT(DISTINCT student_roll) AS active_students FROM tagged GROUP BY cohort_month, order_month ORDER BY cohort_month, order_month;"