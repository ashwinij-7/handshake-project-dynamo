You are given an Apache-style access log at `/app/access.log`.

Parse the log and write a JSON report to `/app/report.json` containing exactly these three fields:

- `total_requests`: integer — the total number of log entries.
- `unique_ips`: integer — the number of distinct client IP addresses.
- `top_path`: string — the URL path that appears most frequently across all request lines.

**Success criteria (all must be satisfied):**

1. `/app/report.json` exists and contains valid JSON.
2. `report.json` contains the key `total_requests` with the correct integer count of log lines.
3. `report.json` contains the key `unique_ips` with the correct integer count of distinct client IPs.
4. `report.json` contains the key `top_path` with the correct string value of the most-requested URL path.
