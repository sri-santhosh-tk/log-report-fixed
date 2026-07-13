There's an Apache-style access log at /app/access.log. Parse it and write a JSON report to /app/report.json containing exactly three fields: total_requests, unique_ips, and top_path.

- total_requests: the total number of request lines in the log.
- unique_ips: the count of distinct client IP addresses across all requests.
- top_path: the request path that appears most often.

Success criteria:
1. /app/report.json exists and is valid JSON with exactly the keys total_requests, unique_ips, and top_path.
2. total_requests matches the true number of lines in /app/access.log.
3. unique_ips matches the true count of distinct IPs in /app/access.log.
4. top_path matches the most frequently requested path in /app/access.log.