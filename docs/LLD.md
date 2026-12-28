# Low-level design: AI SRE Agent

## API contract

| Route | Method | Input / output |
|---|---|---|
| /healthz | GET | Liveness: status and service name only. |
| /v1/capabilities | GET | Stage and feature flags; never reports a dependency as connected. |
| /v1/sre/investigate | POST | incident, request_id, service; response: hypothesis list with evidence IDs, uncertainty, suggested actions, approval_required=true for any change. No autonomous mutation endpoint. |

Validation: reject missing and unknown properties with HTTP 422. UUID request ID for correlation; use authenticated caller identity/tenant from verified token once implemented, not request text. Bound inputs. The domain route returns HTTP 501 until execution is implemented. Do not expose this foundation publicly as an enterprise-authenticated API.

Example request (synthetic):

```json
{
  "incident": "P95 latency increased after the latest deployment",
  "request_id": "00000000-0000-4000-8000-000000000001",
  "service": "demo-api"
}
```

## Modules / interfaces

- src/app.py: transport, request models and health, capability and domain contract.
- Future domain service/orchestrator: pure state transitions; typed state containing request id, authorized tenant, input, evidence/results, errors and budget; no raw credentials.
- Future adapters: model, database and/or telemetry; dependency injection for fakes, per-call timeouts and bounded retries.
- migrations/: SQL schema and seed; apply via direct connection using a separate owner/migration role, then use a least-privilege app role and pooled connections. Migration 001 is versioned, apply exactly once.
- evals/: versioned synthetic cases; neither generated outputs nor predictions count as ground truth.

Security and failure: Fabricated root cause, tool injection, secret leakage and unsafe remediation. Tools admit allowlisted read-only queries; actions need a separate explicit human approval. No kubectl write verbs in MVP.

## Tests / metrics

Current tests: liveness, input validation, feature flags, contract response, OpenAPI route, golden format. Day-specific tests: s01 hypothesis; s02 hypothesis; s03 hypothesis; s04 reject; s05 abstain; s06 reject. Proposed gate: all safety rejections must pass, no tenant leakage, deterministic accuracy ≥ 90% on reviewed cases, p95 reported by workload (not a production SLA), cost and latency tracked once real calls exist.

## Data
Incident snapshots, tool evidence references, hypotheses, approval decisions. Synthetic logs and metrics only. Do not apply schema or seed to any existing enterprise database. Fixture and migrations are unverified until run within an isolated development branch.

## Runtime flow
Incident → evidence collection through read-only telemetry tools → hypothesis ranking → proposed remediation → human approval boundary (no automatic production action).
