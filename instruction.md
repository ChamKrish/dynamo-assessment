Analyze the traffic from the access log file located at `/app/access.log` and summarize the results.

You must save your findings as a JSON report to `/app/report.json` with the following key-value structure:
- `total_requests` (integer): The total number of requests in the log.
- `unique_ips` (integer): The number of unique client IP addresses involved.
- `top_path` (string): The most popular requested page path.
