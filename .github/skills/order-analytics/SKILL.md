---
name: order-analytics
description: Analyze order data and create a self-contained order analytics dashboard. Use when asked for order analytics, transaction summaries, or `/order-analytics` (including `-dashboard`).
---

# Order analytics

Analyze order-level transactions and create a clear dashboard. Never present simulated transactions as real purchase history.

## Choose the data source

- Use a supplied order/transaction file when available. Derive every metric from that file; do not replace real data with fabricated data.
- If the user supplies only customer profiles or lifetime-spend totals, explain that this is not order-level history. Ask whether they want synthetic demo orders or will provide an orders file.
- If the user explicitly chooses synthetic orders, generate and label simulated data. When count and date range are unspecified, a practical demo default is three orders per supplied customer across 2024 through the current date. State these assumptions clearly and never imply they represent actual purchases.
- Preserve user-specified transaction count, date range, columns, and metric definitions when provided.

## Synthetic order records

- Use the supplied customer IDs so every synthetic order references a customer in the source file. Do not copy real customer contact details into transaction data.
- Default columns: Order ID, Customer ID, Order Date, Product Category, Product, Quantity, Unit Price, Order Amount, Order Status, and Payment Method.
- Use stable unique order IDs, valid customer IDs, ISO dates within the selected range, positive integer quantities, and two-decimal numeric amounts. Use fictional product, payment, and status values.
- Save a UTF-8 CSV in the session's persistent `files/` directory. Validate the order count, unique order IDs, customer references, date range, and numeric fields before reporting completion.

## Dashboard

- With `-dashboard`, prioritize creating or refreshing the dashboard. If order-level data is missing, first follow the data-source decision above.
- Create a responsive, self-contained HTML dashboard with inline CSS/JavaScript/SVG and no external network dependencies. Open it in the browser preview and attach it in chat when supported.
- Useful default KPIs and visuals: order count, unique customers, realized/net revenue, average order value, return rate, monthly order activity, order-status mix, revenue by product category, and orders by customer region. Use only fields present in the data.
- For synthetic data using the default statuses Completed, Processing, Cancelled, and Returned, define net revenue as completed-order value less returned-order value; exclude processing and cancelled orders. Define AOV as net revenue divided by completed-order count. If real data uses different status meanings, inspect them and ask when the revenue treatment is unclear.
- Verify the dashboard loads and shows values consistent with the CSV. Clearly mark synthetic data and disclose any assumptions.

## Repository and branch requests

- A file in chat storage is not automatically part of a Git repository. Push only when the user asks; verify the repository is configured, the target branch is clear, and the working tree is safe before staging.
- If repository setup requires adding or cloning, get explicit approval first. Confirm `owner/repo` separately from the branch name. Never infer a branch from a username or repository owner.
- Preserve existing changes, stage only requested files, and never force-push. If creating a commit, use the authenticated Git identity and the required Copilot co-author trailer.
- Verify the pushed commit, branch, and clean status before claiming success. If a push fails, distinguish a local commit from a confirmed remote push.

## Delivery

Open requested outputs and attach the orders CSV and dashboard when supported. Report the synthetic/actual data source, record counts, date range, filenames, and any blocker concisely.
