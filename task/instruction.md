Analyze the Apache-style access log located at `/app/access.log` and generate a summary report in JSON format at `/app/report.json`.

The JSON report must contain the following keys:
1. `total_requests` (integer): The total number of requests in the log.
2. `unique_ips` (integer): The number of unique client IP addresses.
3. `top_path` (string): The path that was requested the most number of times.

You have 120 seconds to complete this task.
