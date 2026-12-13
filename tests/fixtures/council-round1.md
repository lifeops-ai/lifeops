Council brief: A small team is building an internal tool for tracking equipment loans (about 40 users, one web app, one server). Should it store data in SQLite or PostgreSQL?

Round 1 answers (labels are anonymous):

--- Member A ---
PostgreSQL. The team already runs Postgres for two other services, so backups, monitoring and on-call knowledge exist. Concurrent writes from 40 users are fine either way, but Postgres avoids a later migration if the tool grows. Cost: one more database on the existing cluster.

--- Member B ---
PostgreSQL, mostly for operations: point-in-time recovery is already set up for the shared cluster, and SQLite backups would be a new process nobody owns. I would use a separate database and role, not a shared schema.

--- Member C ---
SQLite. 40 users and a single server is well inside what SQLite handles with WAL mode. It removes a network dependency and the tool can be backed up by copying one file with the app's own backup command. The only real risk is if a second app server or a second writer service is added later; that would force a migration.
