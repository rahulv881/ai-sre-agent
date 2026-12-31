"""Synthetic MVP: no external service or secret access on import."""
from uuid import UUID

from fastapi import FastAPI

from src.workflow import run_investigation
from pydantic import BaseModel, ConfigDict, Field

SERVICE = "ai-sre-agent"
app = FastAPI(title="AI SRE Agent", version="0.2.0", description="Portfolio MVP; synthetic data only.")


class IncidentQuery(BaseModel):
    model_config = ConfigDict(extra="forbid")
    incident: str = Field(min_length=1, max_length=3000)
    request_id: UUID
    service: str = Field(min_length=1, max_length=100, pattern=r"^[a-z0-9][a-z0-9-]*$")


@app.get("/healthz")
def health() -> dict[str, str]:
    return {"status": "ok", "service": SERVICE}


@app.get("/v1/capabilities")
def capabilities() -> dict[str, str | bool]:
    return {
        "service": SERVICE,
        "stage": "synthetic_mvp",
        "external_dependencies_enabled": False,
        "domain_execution_enabled": True,
    }


@app.post("/v1/sre/investigate")
def query(request: IncidentQuery) -> dict:
    return run_investigation(request.incident, request.service)
