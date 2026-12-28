# High-level design: AI SRE Agent

## Scope and flow

Incident → evidence collection through read-only telemetry tools → hypothesis ranking → proposed remediation → human approval boundary (no automatic production action).

## Components

- **API service:** independently deployable Python/FastAPI service, versioned HTTP contract, health endpoint, strict request validation.
- **Domain:** FastAPI, LangGraph, read-only simulated Kubernetes/Prometheus/OTel tool adapters; no live cluster required in MVP.
- **Data:** Incident snapshots, tool evidence references, hypotheses, approval decisions. Synthetic logs and metrics only.
- **Model integration:** external provider behind an adapter; timeouts, token limit and retry budget; no real model calls in CI.
- **Security:** Fabricated root cause, tool injection, secret leakage and unsafe remediation. Tools admit allowlisted read-only queries; actions need a separate explicit human approval. No kubectl write verbs in MVP.
- **Operations:** bounded concurrency, request ID, structured logs without prompt bodies/credentials, OpenTelemetry instrumentation in integration milestone. Capture latency, errors, token usage and evaluation drift.
- **Hosting proposal:** Azure Container Apps Consumption, a shared dev environment and independently scoped runtime identities; internal ingress until API authentication is implemented. Neon Postgres per project. Separate CI identity (OIDC, main-only) from runtime identity. Key Vault secret references scoped to the relevant application. More powerful infrastructure (AKS/OpenSearch) only after workload evidence and budget approval.

## Non-goals
Production-grade SLA, real customer/patient data, paid load runs, autonomous remediation, fine-tuning, Hugging Face datasets. Spider integration is deferred for Analytics MVP.

## Success criteria
Deterministic contract tests green; no credentials in code/logs; all domain golden cases measured before calling the MVP complete. Build telemetry fixtures, read-only tools and incident investigation graph on Day 4.

The current release only establishes foundational API, fixtures, tests and infrastructure templates. No real auth, model pipeline, or hosted application is claimed.
