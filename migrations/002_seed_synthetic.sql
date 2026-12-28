INSERT INTO sre.incidents VALUES ('demo-01','demo-api','2026-12-28T09:00:00Z','Latency regression after rollout') ON CONFLICT DO NOTHING;
INSERT INTO sre.evidence VALUES ('e-01','demo-01','metrics','{"p95_ms":1200,"baseline_ms":200,"pod_restarts":4}') ON CONFLICT DO NOTHING;
