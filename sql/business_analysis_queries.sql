-- =====================================================
-- APEXPLANET TASK 2 - SQL BUSINESS ANALYSIS QUERIES
-- =====================================================
-- Database: retail_sales.db
-- Table: sales
-- Total Records: 1000
-- Generated: 2026-12-29 15:24:43
-- =====================================================


-- =====================================================
-- Question 1: Top 5 Products by Revenue
-- =====================================================


        SELECT 
            product_name,
            category,
            COUNT(*) as order_count,
            SUM(quantity) as total_units_sold,
            SUM(total_amount) as total_revenue,
            AVG(total_amount) as avg_order_value
        FROM sales
        GROUP BY product_name, category
        ORDER BY total_revenue DESC
        LIMIT 5;
        

-- Results Preview:
-- 5 rows returned
-- --------------------------------------------------


-- =====================================================
-- Question 2: Monthly Sales Trend
-- =====================================================


        SELECT 
            strftime('%Y', order_date) as year,
            strftime('%m', order_date) as month,
            COUNT(*) as total_orders,
            SUM(total_amount) as monthly_revenue,
            SUM(profit) as monthly_profit,
            AVG(total_amount) as avg_order_value
        FROM sales
        GROUP BY year, month
        ORDER BY year, month;
        

-- Results Preview:
-- 24 rows returned
-- --------------------------------------------------


-- =====================================================
-- Question 3: Category Revenue Analysis
-- =====================================================


        SELECT 
            category,
            COUNT(*) as total_orders,
            SUM(quantity) as total_units,
            SUM(total_amount) as total_revenue,
            SUM(profit) as total_profit,
            AVG(total_amount) as avg_order_value,
            ROUND((SUM(profit) * 100.0 / SUM(total_amount)), 2) as profit_margin_pct
        FROM sales
        GROUP BY category
        ORDER BY total_revenue DESC;
        

-- Results Preview:
-- 5 rows returned
-- --------------------------------------------------


-- =====================================================
-- Question 4: Regional Sales Analysis
-- =====================================================


        SELECT 
            region,
            COUNT(*) as total_orders,
            COUNT(DISTINCT customer_id) as unique_customers,
            SUM(total_amount) as total_revenue,
            SUM(profit) as total_profit,
            AVG(total_amount) as avg_order_value,
            ROUND(AVG(quantity), 2) as avg_items_per_order
        FROM sales
        GROUP BY region
        ORDER BY total_revenue DESC;
        

-- Results Preview:
-- 4 rows returned
-- --------------------------------------------------


-- =====================================================
-- Question 5: Average Order Value by Category
-- =====================================================


        SELECT 
            category,
            COUNT(*) as order_count,
            MIN(total_amount) as min_order_value,
            AVG(total_amount) as avg_order_value,
            MAX(total_amount) as max_order_value,
            ROUND(AVG(quantity), 2) as avg_quantity
        FROM sales
        GROUP BY category
        ORDER BY avg_order_value DESC;
        

-- Results Preview:
-- 5 rows returned
-- --------------------------------------------------


-- =====================================================
-- Question 6: Product Profit Margin Analysis
-- =====================================================


        SELECT 
            product_name,
            category,
            COUNT(*) as times_sold,
            SUM(total_amount) as total_revenue,
            SUM(profit) as total_profit,
            ROUND((SUM(profit) * 100.0 / SUM(total_amount)), 2) as profit_margin_pct
        FROM sales
        GROUP BY product_name, category
        HAVING COUNT(*) >= 5
        ORDER BY profit_margin_pct DESC
        LIMIT 10;
        

-- Results Preview:
-- 10 rows returned
-- --------------------------------------------------


-- =====================================================
-- Question 7: Customer Segment Analysis
-- =====================================================


        SELECT 
            CASE 
                WHEN total_amount < 100 THEN 'Low Value'
                WHEN total_amount BETWEEN 100 AND 500 THEN 'Medium Value'
                WHEN total_amount BETWEEN 501 AND 1000 THEN 'High Value'
                ELSE 'Premium Value'
            END as customer_segment,
            COUNT(*) as transaction_count,
            COUNT(DISTINCT customer_id) as unique_customers,
            SUM(total_amount) as total_revenue,
            SUM(profit) as total_profit,
            AVG(total_amount) as avg_transaction_value,
            ROUND((COUNT(*) * 100.0 / (SELECT COUNT(*) FROM sales)), 2) as pct_of_transactions
        FROM sales
        GROUP BY customer_segment
        ORDER BY avg_transaction_value DESC;
        

-- Results Preview:
-- 4 rows returned
-- --------------------------------------------------

