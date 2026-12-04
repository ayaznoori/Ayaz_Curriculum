#!/bin/bash
set -e
DB="/tmp/campus_snack_cte.db"
SQL="$(dirname "$0")/campus_snack_joins.sql"
rm -f "$DB"
sqlite3 "$DB" < "$SQL"
q() { echo "===== $1 ====="; sqlite3 -header -column "$DB" "$2"; echo; }
q line_avg "WITH line_totals AS (
  SELECT order_id, qty * unit_price_rupees AS line_rupees FROM campus_snack_orders)
SELECT ROUND(AVG(line_rupees), 2) AS avg_line_rupees FROM line_totals;"
q big_lines "WITH line_totals AS (
  SELECT order_id, snack_name, qty * unit_price_rupees AS line_rupees FROM campus_snack_orders)
SELECT order_id, snack_name, line_rupees FROM line_totals
WHERE line_rupees > 200 ORDER BY line_rupees DESC, order_id LIMIT 3;"
q nested_count "SELECT COUNT(*) AS above_avg_lines FROM campus_snack_orders
WHERE qty * unit_price_rupees > (SELECT AVG(qty * unit_price_rupees) FROM campus_snack_orders);"
q cte_count "WITH avg_line AS (
  SELECT AVG(qty * unit_price_rupees) AS cut FROM campus_snack_orders)
SELECT COUNT(*) AS above_avg_lines FROM campus_snack_orders
WHERE qty * unit_price_rupees > (SELECT cut FROM avg_line);"
q chain_block "WITH per_block AS (
  SELECT block_code, SUM(qty * unit_price_rupees) AS block_rev
  FROM campus_snack_orders GROUP BY block_code),
avg_block AS (SELECT AVG(block_rev) AS mean_rev FROM per_block)
SELECT block_code, block_rev FROM per_block
WHERE block_rev > (SELECT mean_rev FROM avg_block) ORDER BY block_rev DESC, block_code;"
q savoury_n "WITH joined AS (
  SELECT o.order_id, m.food_group FROM campus_snack_orders o
  INNER JOIN campus_snack_menu m ON m.snack_name = o.snack_name)
SELECT COUNT(*) AS savoury_line_count FROM joined WHERE food_group = 'savoury';"
q top_sav_snacks "WITH joined AS (
  SELECT o.snack_name, m.food_group, o.qty * o.unit_price_rupees AS line_rupees
  FROM campus_snack_orders o INNER JOIN campus_snack_menu m ON m.snack_name = o.snack_name),
savoury AS (SELECT snack_name, line_rupees FROM joined WHERE food_group = 'savoury'),
by_snack AS (SELECT snack_name, SUM(line_rupees) AS snack_rev FROM savoury GROUP BY snack_name)
SELECT snack_name, snack_rev FROM by_snack ORDER BY snack_rev DESC, snack_name LIMIT 5;"
q savoury_blocks "WITH j AS (
  SELECT o.block_code, o.qty * o.unit_price_rupees AS lr, m.food_group
  FROM campus_snack_orders o JOIN campus_snack_menu m USING (snack_name)),
s AS (SELECT block_code, lr FROM j WHERE food_group = 'savoury'),
b AS (SELECT block_code, SUM(lr) AS savoury_rev FROM s GROUP BY block_code)
SELECT block_code, savoury_rev FROM b ORDER BY savoury_rev DESC, block_code;"