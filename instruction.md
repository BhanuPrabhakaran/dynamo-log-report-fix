
There is an access log at /app/access.log. Parse it and produce a
short JSON summary. Specifically:
 
1. Read the access log at /app/access.log.
2. Count the total number of requests (total_requests).
3. Count the number of unique client IPs (unique_ips).
4. Identify the single most-requested path (top_path).
5. Save the results as JSON to /app/report.json with exactly these three fields: total_requests, unique_ips, top_path.