SELECT 
    u.name AS user_name,
    u.email AS user_email,
    o.id AS order_id,
    o.order_date,
    p.name AS product_name,
    oi.quantity,
    oi.price AS item_total,
    pay.status AS payment_status
FROM users u
INNER JOIN orders o ON u.id = o.user_id
INNER JOIN order_items oi ON o.id = oi.order_id
INNER JOIN products p ON oi.product_id = p.id
LEFT JOIN payments pay ON o.id = pay.order_id
ORDER BY o.id, oi.id;

