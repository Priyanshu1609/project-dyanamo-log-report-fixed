There is an access log located at `/app/access.log`. Analyze the traffic and save a summary JSON report at `/app/report.json`.

Success criteria:
1. Save the findings to `/app/report.json` as a valid JSON file.
2. The JSON report contains the correct total number of requests under the key "total_requests".
3. The JSON report contains the correct number of unique client IP addresses under the key "unique_ips".
4. The JSON report contains the correct most popular request path under the key "top_path".
