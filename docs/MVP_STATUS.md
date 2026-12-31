# Synthetic MVP checkpoint — 31 December 2026

Read-only synthetic incident triage, scenario-based simulated metrics, hypotheses and recommended checks. Never calls or modifies a cluster.

## Not yet implemented or verified

No actual Kubernetes/Prometheus integration, LangGraph orchestration, approval state machine or runtime telemetry yet.

## Deployment gate

The existing OIDC federation is main-only; PR workflows remain keyless. Cloud deployment requires an owner-reviewed main promotion and confirmation of an existing app target or approval for new paid resources. Do not broaden federation, provision resources or deploy unreviewed PR code. Existing Bicep is staged, not proof of a live app.
