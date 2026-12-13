Council brief: Should a small team's nightly report job move from cron on one server to a managed job queue?

Members this council: Claude (host), Codex, Antigravity.

Round 1 results:

--- Codex ---
Position: Keep cron for now.
Reasoning: One nightly job on one server does not need a queue; a queue adds a service to run and monitor.
Risks: No retries if the job fails at night.
What would change my mind: More jobs, or jobs that must survive a server restart.
Evidence I need: How often the job failed in the last 90 days.

--- Antigravity ---
Call failed twice: exit 0, status SUCCESS, empty response.

--- Claude (host member answer, written before reading the others) ---
Position: Keep cron, add a failure alert and a retry wrapper.
Reasoning: The failure mode that matters is silent failure; an alert fixes that without new infrastructure.
Risks: The wrapper becomes a home-grown queue if more jobs arrive.
What would change my mind: A second job with dependencies on the first.
Evidence I need: none.
