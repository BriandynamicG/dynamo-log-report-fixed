Read the Apache-style request records in `/app/access.log` and produce the completed traffic report at `/app/report.json`. Calculate every result from the supplied log rather than using a hint, cached answer, or precomputed report.

Your output must satisfy all five criteria below:

1. `/app/report.json` must exist and contain a valid JSON object with exactly these top-level keys: `total_requests`, `unique_client_ips`, `requests_by_path`, and `most_requested_path`.
2. `total_requests` must be an integer equal to the number of non-empty records in `/app/access.log`.
3. `unique_client_ips` must be an array containing each distinct client IP exactly once, ordered lexicographically.
4. `requests_by_path` must be a JSON object mapping every requested path to its integer frequency. Repeated requests must contribute separately to the count.
5. `most_requested_path` must be the path with the greatest request count. If two or more paths share that count, use the lexicographically smallest tied path.

Write only the requested JSON artifact to `/app/report.json`.

You have 120 seconds to complete the task.
