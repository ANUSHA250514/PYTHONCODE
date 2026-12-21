# Customer and Order Analytics

## Overview

This demo workflow provides a synthetic customer dataset, a customer analytics dashboard, synthetic order records, and an order analytics dashboard. The customer profiles and order transactions are fictional and are intended for demonstration only. They are not CRM data, actual purchase history, or a forecast.

## Customer data

`customers_10000.csv` contains exactly 10,000 synthetic customer records. Its fields include customer ID, name, email, phone, street address, city/region, postal code, country, date of birth, account status, registration date, and lifetime spend.

The dataset uses `example.test` email addresses, phone numbers from the reserved `+1-202-555-0100`–`+1-202-555-0199` fictional range, and invented street addresses. Repeated phone values are intentional because that reserved range is smaller than the dataset.

### Customer dashboard

`customers_analytics_dashboard.html` is a self-contained snapshot based on the CSV. It presents customer count, active-account share, total/average/median lifetime spend, registration trends, account-status mix, regional distribution, and lifetime-spend ranges. It has no external network dependencies.

## Order data

`orders_analytics.csv` is a synthetic transaction sample generated from the 10,000 customer IDs because no real order history was provided. It contains 30,000 orders—three per customer—dated from 2024-01-01 through 2026-12-21. Each order has an order ID, customer ID, order date, product category/product, quantity, unit price, order amount, order status, and payment method.

These simulated orders are independent of each customer's `Lifetime Spend`; their amounts do not reconcile to that field. The generated order history should not be interpreted as purchases made by real people.

### Order dashboard and metric definitions

`orders_analytics_dashboard.html` is a self-contained snapshot from the synthetic order CSV. It shows total orders, unique customers, net fulfilled revenue, average order value, return rate, monthly order activity, status mix, revenue by category, and orders by customer region.

For this demo, **net fulfilled revenue** is completed-order value minus returned-order value; processing and cancelled orders are excluded. **Average order value** is net fulfilled revenue divided by the completed-order count. **Return rate** is returned orders divided by all orders. These are demo definitions; for real order data, confirm the business meaning of each status before calculating revenue.

## Viewing and refreshing

Open either HTML file in a browser. The dashboards are generated snapshots: changing a CSV does not update its dashboard automatically. Regenerate the dashboard from the changed CSV to keep its metrics current.

The customer workflow is described in `.github/skills/synthetic-customer-analytics/SKILL.md`. The order workflow is described in `.github/skills/order-analytics/SKILL.md` and can be invoked as `/order-analytics` when the repository skill is available. If a dashboard is requested without order-level data, the order workflow asks whether to create clearly labeled synthetic orders or use a supplied order file.

## Data limitations

- All names, addresses, contact values, customer records, and orders are synthetic.
- The synthetic order count, products, prices, dates, and statuses are illustrative assumptions, not business facts.
- Regional charts group orders by the associated synthetic customer's state or region.
- No external sources or live services are used by the HTML dashboards.
