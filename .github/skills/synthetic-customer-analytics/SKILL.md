---
name: synthetic-customer-analytics
description: Generate a synthetic customer CSV and a self-contained analytics dashboard from it, then open both for review. Use when asked for bulk demo customer records, a customer analytics dashboard, or both.
---

# Synthetic customer data and analytics

Create a fictional customer dataset and a dashboard that summarizes it. Keep the work local unless the user specifically requests another destination.

## Requirements

- Honor the exact record count requested. If the user asks for 10,000 customers without another count, create exactly 10,000 data rows, excluding the header.
- Use synthetic, non-identifying data only. Do not copy real customer records or use real people's contact details.
- Use clearly reserved values: emails on `example.test`; phone numbers from a fictional/reserved range such as `+1-202-555-01xx` (repeats are acceptable); invented street addresses. Do not generate apparently deliverable email addresses or unreserved phone numbers.
- Default columns: Customer ID, Full Name, Email, Phone, Address, City, State or Region, Postal Code, Country, Date of Birth, Account Status, Registration Date, and Lifetime Spend. Preserve any user-specified schema and omit fields they exclude.
- Write a UTF-8 CSV with a header, stable unique customer IDs, quoted/escaped fields as needed, and consistent dates and currency numbers. Validate the output row count and required columns before reporting completion.
- Save generated files in the session's persistent `files/` directory. Open the CSV with an appropriate local viewer when asked.

## Dashboard

When the user asks for analytics or a dashboard, derive every value from the generated CSV. Create a self-contained, responsive HTML dashboard with no external network dependencies and open it in a browser preview. Include useful measures such as customer count, active-account share, total/average/median lifetime spend, registration trend, account-status mix, regional distribution, and spend-range distribution. Adapt the metrics to the user's data and clearly label synthetic data.

Validate that the dashboard loads and displays the expected record count and key summaries. Do not claim a chart or metric was validated if it was not.

## Repository and branch requests

A generated file in chat storage is not automatically in a Git repository. Before attempting a push, verify that the target repository is configured and that the requested branch is identified. If no repository is configured, explain that the user must add/select the repository in Copilot; do not claim to have staged, committed, or pushed anything. If a provided name could refer to a repository or a branch, ask the user to clarify. Preserve existing repository changes and follow the user's requested commit/push scope.

## Delivery

Report the generated file locations and record count. Open requested outputs, and attach the resulting CSV or dashboard file to the chat when supported. Keep the final summary brief and state any blocker plainly.
