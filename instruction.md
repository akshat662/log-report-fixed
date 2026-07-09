# Log Report

Read the Apache-style access log located at:

`/app/access.log`

Generate a JSON report at:

`/app/report.json`

The report must be a JSON object containing exactly the following fields:

- `total_requests` (integer): the total number of requests in the log.
- `unique_ips` (integer): the number of distinct client IP addresses found in the log.
- `top_path` (string): the request path that appears most frequently in the log.

No additional output files are required.