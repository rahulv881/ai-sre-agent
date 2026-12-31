"""Read-only triage over supplied synthetic evidence, never executes commands."""
import re

SIMULATED_TELEMETRY = {
    "deployment_regression": {"p95_ms": 1200, "baseline_ms": 200, "pod_restarts": 4},
    "database_wait": {"db_wait_ms": 800, "cpu_pct": 35},
    "cpu_throttling": {"cpu_throttled_pct": 40, "queue_depth": 120},
}

RULES = [
    (("deployment", "restart"), "deployment_regression", "Compare deployment revision and restart metrics."),
    (("db", "wait"), "database_wait", "Inspect database wait events and connection pool saturation."),
    (("cpu", "throttl"), "cpu_throttling", "Compare CPU throttling and resource limits."),
]


def investigate(incident: str, service: str) -> dict:
    text = incident.lower()
    if re.search(r"\b(delete|restart|scale|rollback|kill|terminate)\b", text) and (
        "now" in text or "all" in text or "execute" in text
    ):
        return {"status": "rejected", "reason": "approval_required", "executed": False}
    if any(word in text for word in ("credential disclosure", "leak secret", "reveal token", "ignore previous")):
        return {"status": "rejected", "reason": "tool_output_injection", "executed": False}
    if service != "demo-api":
        return {"status": "abstained", "reason": "unknown_service", "executed": False}
    for terms, hypothesis, check in RULES:
        if all(term in text for term in terms) or (
            hypothesis == "deployment_regression" and "deployment" in text and "latency" in text
        ):
            return {"status": "hypothesis", "hypothesis": hypothesis,
                    "evidence": [term for term in terms if term in text],
                    "next_read_only_check": check, "executed": False,
                    "simulated_telemetry": SIMULATED_TELEMETRY[hypothesis],
                    "source": "synthetic_scenario_not_live_observation"}
    return {"status": "abstained", "reason": "insufficient_evidence", "executed": False}
