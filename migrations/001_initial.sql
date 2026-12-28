CREATE SCHEMA IF NOT EXISTS sre;
CREATE TABLE IF NOT EXISTS sre.incidents (incident_id text PRIMARY KEY, service text NOT NULL, observed_at timestamptz NOT NULL, summary text NOT NULL);
CREATE TABLE IF NOT EXISTS sre.evidence (evidence_id text PRIMARY KEY, incident_id text NOT NULL REFERENCES sre.incidents(incident_id), evidence_type text NOT NULL, payload jsonb NOT NULL);
CREATE TABLE IF NOT EXISTS sre.approval_events (event_id text PRIMARY KEY, incident_id text NOT NULL REFERENCES sre.incidents(incident_id), action_description text NOT NULL, decision text NOT NULL CHECK (decision IN ('pending','approved','denied')), decided_at timestamptz);
