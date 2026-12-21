---
name: synthetic-customer-analytics
description: Generate fictional customer CSV data and a self-contained analytics dashboard, validate and open the outputs, and optionally place them and this skill in a configured Git branch.
---

# Synthetic customer data and analytics

Use this workflow when the user asks for demo customer details, a customer CSV, an analytics dashboard for that data, or a reusable skill based on this workflow. Use only synthetic records and keep generated files in the session's persistent `files/` directory unless the user specifies another destination.

## Understand the request

- Honor the user's requested record count exactly. If they request 10,000 customers, produce 10,000 data rows plus one header row.
- Preserve requested fields, exclusions, formats, and destinations. If no schema is given, use: Customer ID, Full Name, Email, Phone, Address, City, State or Region, Postal Code, Country, Date of Birth, Account Status, Registration Date, and Lifetime Spend.
- Do not infer a target repository or branch from a bare username or repository name. Ask which one it identifies when ambiguous.

## Generate the CSV

- Create fictional, non-identifying records; never copy real customer data or contact information.
- Use reserved values: emails at `example.test`; phone numbers only from the fictional/reserved `+1-202-555-0100` through `+1-202-555-0199` range (repeats are acceptable); and clearly invented street addresses. Do not generate apparently deliverable email addresses or unreserved phone numbers.
- Use stable unique customer IDs, consistent ISO dates, valid CSV quoting, and numeric spend values with two decimal places. Save UTF-8 CSV with a header.
- Validate the exact data-row count, required columns, unique IDs, date/amount formatting, and safe synthetic contact patterns before claiming completion.
- When the user asks to open the CSV, open it with an available local viewer and make the file available in chat when supported.

## Create the analytics dashboard

- Derive every metric from the CSV; never invent or hard-code summary values.
- Create a responsive, self-contained HTML dashboard with inline CSS/JavaScript/SVG and no external network dependencies. Open it in the browser preview.
- Useful default summaries include customer count, active-account share, total/average/median lifetime spend, registration trend, account-status mix, regional distribution, and spend-range distribution. Adapt charts to the actual data and label synthetic data clearly.
- Verify the dashboard loads and shows the expected customer count and summaries. Do not claim unperformed checks.

## Workbook requests

If the user explicitly asks for an Excel workbook, follow the available native Excel workflow rather than scripting an `.xlsx`. If sign-in or a native operation is unavailable or fails, report that plainly; do not retry an uncertain workbook mutation or silently substitute another format. Offer or create CSV/HTML outputs only when they satisfy the user's request.

## Repository and branch requests

- A file in chat storage is not automatically part of a Git repository. Use a configured repository; if none is configured, tell the user to add/select it in Copilot instead of pretending the file can be pushed.
- Before registering or cloning a repository, obtain the user's explicit go-ahead. Confirm the repository (`owner/repo`) and exact target branch; the repository owner is not a branch name. Use the default branch only when the user selects it or clearly authorizes it.
- Preserve existing work. Check branch and working-tree status, stage only the requested outputs and skill file, and never force-push. If creating a commit, use the repository's authenticated identity and include the Copilot co-author trailer required by the environment.
- Verify the push result, final commit, target branch, and clean status before reporting success. If a push fails, say whether a local commit remains and do not claim remote success.
- When the user asks to preserve this workflow as a skill, write it to `.github/skills/synthetic-customer-analytics/SKILL.md` in the selected repository, or save a standalone `SKILL.md` in session files when no repository is configured.

## Delivery

Open requested outputs and attach the CSV, dashboard, or skill file to chat when supported. State record count, filenames, destination/branch, and blockers concisely; distinguish local artifacts from files successfully pushed to a remote repository.
