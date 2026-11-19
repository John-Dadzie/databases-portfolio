-- Module 6b: PostgreSQL server bench
-- Run after connecting to the instructor-assigned pod database.
-- This file contains no credentials.

CREATE TABLE IF NOT EXISTS module06b_server_demo (
    id INTEGER PRIMARY KEY,
    machine_name TEXT NOT NULL,
    status TEXT NOT NULL,
    updated_by TEXT NOT NULL
);

INSERT INTO module06b_server_demo
    (id, machine_name, status, updated_by)
VALUES
    (1, 'cnc-demo-01', 'ready', 'initial-setup'),
    (2, 'cnc-demo-02', 'ready', 'initial-setup'),
    (3, 'molder-demo-01', 'maintenance', 'initial-setup')
ON CONFLICT (id) DO NOTHING;

SELECT *
FROM module06b_server_demo
ORDER BY id;

-- Concurrency exercise:
-- Tab A:
-- BEGIN;
-- UPDATE module06b_server_demo
-- SET status = 'running', updated_by = 'tab-A'
-- WHERE id = 1;
-- Leave this transaction open.

-- Tab B, while Tab A remains open:
-- UPDATE module06b_server_demo
-- SET status = 'inspection', updated_by = 'tab-B'
-- WHERE id = 1;
-- Observe whether it waits.

-- Tab A:
-- COMMIT;

-- Tab B:
-- Observe whether the waiting update completes.
-- SELECT * FROM module06b_server_demo WHERE id = 1;
