ALTER TABLE reconciliations
ADD COLUMN execution_id INTEGER
REFERENCES robot_executions(id);

CREATE INDEX idx_reconciliations_execution_id
ON reconciliations(execution_id);