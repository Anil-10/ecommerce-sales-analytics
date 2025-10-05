-- ============================================================
-- E-Commerce Sales Analytics — SQL Query Workbook
-- Database: PostgreSQL / MySQL compatible
-- Table: ecommerce_orders
-- ============================================================

-- ── 1. Overall KPIs ──────────────────────────────────────────────────────────
SELECT
    COUNT(DISTINCT OrderID)          AS total_orders,
    COUNT(DISTINCT CustomerID)       AS unique_customers,
    ROUND(SUM(TotalPrice), 2)        AS total_revenue,
    ROUND(AVG(TotalPrice), 2)        AS avg_order_value,
    ROUND(SUM(DiscountAmount), 2)    AS total_discount_given,
    ROUND(AVG(Rating), 2)            AS avg_customer_rating
FROM ecommerce_orders;


-- ── 2. Monthly revenue trend ─────────────────────────────────────────────────
SELECT
    DATE_FORMAT(OrderDate, '%Y-%m')  AS month,
    COUNT(OrderID)                   AS orders,
    ROUND(SUM(TotalPrice), 2)        AS monthly_revenue,
    ROUND(AVG(TotalPrice), 2)        AS avg_order_value
FROM ecommerce_orders
GROUP BY DATE_FORMAT(OrderDate, '%Y-%m')
ORDER BY month;


-- ── 3. Revenue and orders by product category ────────────────────────────────
SELECT
    Category,
    COUNT(OrderID)                         AS total_orders,
    ROUND(SUM(TotalPrice), 2)              AS total_revenue,
    ROUND(AVG(TotalPrice), 2)              AS avg_order_value,
    ROUND(AVG(DiscountPct), 1)             AS avg_discount_pct,
    ROUND(SUM(TotalPrice) * 100.0
          / SUM(SUM(TotalPrice)) OVER (), 2) AS revenue_share_pct
FROM ecommerce_orders
GROUP BY Category
ORDER BY total_revenue DESC;


-- ── 4. Country-level performance ─────────────────────────────────────────────
SELECT
    Country,
    COUNT(OrderID)                   AS orders,
    COUNT(DISTINCT CustomerID)       AS unique_customers,
    ROUND(SUM(TotalPrice), 2)        AS total_revenue,
    ROUND(AVG(TotalPrice), 2)        AS avg_order_value,
    ROUND(AVG(Rating), 2)            AS avg_rating
FROM ecommerce_orders
GROUP BY Country
ORDER BY total_revenue DESC;


-- ── 5. Payment method breakdown ──────────────────────────────────────────────
SELECT
    PaymentMethod,
    COUNT(OrderID)                   AS orders,
    ROUND(SUM(TotalPrice), 2)        AS revenue,
    ROUND(AVG(TotalPrice), 2)        AS avg_order_value,
    ROUND(AVG(DiscountPct), 1)       AS avg_discount_pct
FROM ecommerce_orders
GROUP BY PaymentMethod
ORDER BY revenue DESC;


-- ── 6. Shipping status analysis ───────────────────────────────────────────────
SELECT
    ShippingStatus,
    COUNT(OrderID)                               AS orders,
    ROUND(COUNT(OrderID) * 100.0 /
          (SELECT COUNT(*) FROM ecommerce_orders), 2) AS pct_of_total,
    ROUND(SUM(TotalPrice), 2)                    AS revenue_at_risk,
    ROUND(AVG(TotalPrice), 2)                    AS avg_order_value
FROM ecommerce_orders
GROUP BY ShippingStatus
ORDER BY orders DESC;


-- ── 7. Revenue lost to returns and cancellations ─────────────────────────────
SELECT
    ShippingStatus,
    COUNT(OrderID)               AS count,
    ROUND(SUM(TotalPrice), 2)    AS revenue_impact
FROM ecommerce_orders
WHERE ShippingStatus IN ('Returned', 'Cancelled')
GROUP BY ShippingStatus;


-- ── 8. Discount efficiency — do high discounts drive more revenue? ───────────
SELECT
    DiscountPct,
    COUNT(OrderID)               AS orders,
    ROUND(AVG(TotalPrice), 2)    AS avg_order_value,
    ROUND(SUM(TotalPrice), 2)    AS total_revenue,
    ROUND(SUM(DiscountAmount), 2) AS total_discount_given
FROM ecommerce_orders
GROUP BY DiscountPct
ORDER BY DiscountPct;


-- ── 9. Top 10 highest-value customers ────────────────────────────────────────
SELECT
    CustomerID,
    COUNT(OrderID)               AS total_orders,
    ROUND(SUM(TotalPrice), 2)    AS lifetime_value,
    ROUND(AVG(TotalPrice), 2)    AS avg_order_value,
    MIN(OrderDate)               AS first_order,
    MAX(OrderDate)               AS last_order
FROM ecommerce_orders
GROUP BY CustomerID
ORDER BY lifetime_value DESC
LIMIT 10;


-- ── 10. Seasonal quarter analysis ────────────────────────────────────────────
SELECT
    CONCAT('Q', QUARTER(OrderDate)) AS quarter,
    COUNT(OrderID)                   AS orders,
    ROUND(SUM(TotalPrice), 2)        AS revenue,
    ROUND(AVG(Rating), 2)            AS avg_rating,
    ROUND(AVG(DiscountPct), 1)       AS avg_discount
FROM ecommerce_orders
GROUP BY QUARTER(OrderDate)
ORDER BY QUARTER(OrderDate);


-- ── 11. Weekday vs weekend order pattern ────────────────────────────────────
SELECT
    CASE WHEN DAYOFWEEK(OrderDate) IN (1,7) THEN 'Weekend' ELSE 'Weekday' END AS day_type,
    COUNT(OrderID)               AS orders,
    ROUND(SUM(TotalPrice), 2)    AS revenue,
    ROUND(AVG(TotalPrice), 2)    AS avg_order_value
FROM ecommerce_orders
GROUP BY day_type;


-- ── 12. Rating-based revenue segmentation ────────────────────────────────────
SELECT
    Rating,
    COUNT(OrderID)                   AS orders,
    ROUND(SUM(TotalPrice), 2)        AS total_revenue,
    ROUND(AVG(TotalPrice), 2)        AS avg_order_value,
    ROUND(AVG(DiscountPct), 1)       AS avg_discount_pct
FROM ecommerce_orders
GROUP BY Rating
ORDER BY Rating DESC;
