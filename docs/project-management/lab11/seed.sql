BEGIN;
DO $$ BEGIN
  IF current_database() <> 'techstore_lab10_test' THEN RAISE EXCEPTION 'Lab10 database required'; END IF;
END $$;
LOCK TABLE categories, products IN SHARE ROW EXCLUSIVE MODE;
INSERT INTO categories (name)
SELECT label FROM (VALUES ('LAB11-A'), ('LAB11-B')) AS fixture(label)
WHERE NOT EXISTS (SELECT 1 FROM categories WHERE name = label);
INSERT INTO products (category_id,name,description,price,stock_quantity,brand,is_active)
SELECT c.id, label, 'Synthetic QA fixture', 1000+n, 20, 'LAB11', true
FROM generate_series(1,80) AS n
JOIN categories c ON c.name = CASE WHEN n%2=0 THEN 'LAB11-A' ELSE 'LAB11-B' END
CROSS JOIN LATERAL (SELECT 'LAB11-' || lpad(n::text,3,'0') AS label) names
WHERE NOT EXISTS (SELECT 1 FROM products WHERE name=label);
COMMIT;
