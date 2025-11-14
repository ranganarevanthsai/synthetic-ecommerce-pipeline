SELECT 
    c.name AS customer_name,
    o.order_id,
    p.product_name,
    oi.quantity,
    p.price,
    o.total_amount,
    pay.payment_method,
    pay.payment_status
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
JOIN payments pay ON o.order_id = pay.order_id
WHERE pay.payment_status = 'Success'
ORDER BY o.order_date DESC;