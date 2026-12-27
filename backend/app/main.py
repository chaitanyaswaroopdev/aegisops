import os
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(title="AegisOps API", version="1.0.0")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

RUNBOOKS_DIR = Path(__file__).resolve().parents[2] / "runbooks"

INCIDENTS = [
    {
        "id": "INC-101",
        "title": "AKS Pod payments-api stuck in ImagePullBackOff",
        "service": "AKS / ACR",
        "severity": "High",
        "runbook": "aks-imagepullbackoff.md",
        "sample_log": "Failed to pull image 'aegisacr.azurecr.io/payments-api:v2.1': unauthorized: authentication required",
    },
    {
        "id": "INC-102",
        "title": "AKS Pod auth-service CrashLoopBackOff (OOMKilled)",
        "service": "AKS",
        "severity": "Critical",
        "runbook": "aks-crashloopbackoff.md",
        "sample_log": "State: Waiting, Reason: CrashLoopBackOff | Last State: Terminated, Reason: OOMKilled, Exit Code: 137",
    },
    {
        "id": "INC-103",
        "title": "Key Vault 403 Forbidden during pod startup",
        "service": "Azure Key Vault",
        "severity": "High",
        "runbook": "keyvault-403.md",
        "sample_log": "SecretClient.get_secret failed: (Forbidden) Caller is not authorized to perform action on resource",
    },
    {
        "id": "INC-104",
        "title": "NSG blocking inbound TCP 8080 on app subnet",
        "service": "Azure Networking / NSG",
        "severity": "Medium",
        "runbook": "nsg-blocked-port.md",
        "sample_log": "dial tcp 10.0.1.4:8080: i/o timeout - blocked by subnet NSG default rule",
    },
    {
        "id": "INC-105",
        "title": "Terraform state lock conflict in CI/CD pipeline",
        "service": "Terraform / Azure Storage",
        "severity": "Medium",
        "runbook": "terraform-state-lock.md",
        "sample_log": "Error: Error acquiring the state lock | Lock Info: ID: 9c4b2e1f-a821-4d30-9f12",
    },
    {
        "id": "INC-106",
        "title": "Private AKS API server / VNet DNS timeout on port 443",
        "service": "AKS / Private DNS / VNet",
        "severity": "High",
        "runbook": "aks-private-dns-timeout.md",
        "sample_log": "dial tcp 10.1.0.94:443: i/o timeout - privatelink.azmk8s.io DNS lookup failed",
    },
]

HISTORY: List[dict] = []


class DiagnoseRequest(BaseModel):
    incident_id: Optional[str] = None
    error_log: str
    mode: str = "demo"


def load_runbook(filename: str) -> str:
    path = RUNBOOKS_DIR / filename
    if path.exists():
        return path.read_text(encoding="utf-8")
    return "Runbook not found."


def match_incident(error_log: str, incident_id: Optional[str]) -> dict:
    if incident_id:
        for inc in INCIDENTS:
            if inc["id"] == incident_id:
                return inc
    text = error_log.lower()
    if "privatelink" in text or "private dns" in text or "443" in text or "dns" in text:
        return INCIDENTS[5]
    if "imagepull" in text or "unauthorized" in text or "acr" in text:
        return INCIDENTS[0]
    if "crashloop" in text or "oomkilled" in text or "137" in text:
        return INCIDENTS[1]
    if "keyvault" in text or "403" in text or "forbidden" in text:
        return INCIDENTS[2]
    if "nsg" in text or "timeout" in text or "8080" in text:
        return INCIDENTS[3]
    if "terraform" in text or "state lock" in text:
        return INCIDENTS[4]
    return INCIDENTS[0]


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "mode": os.getenv("AEGIS_MODE", "demo"),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/incidents")
def get_incidents(q: Optional[str] = None):
    if not q:
        return {"incidents": INCIDENTS}
    query = q.lower().strip()
    filtered = [
        inc for inc in INCIDENTS
        if query in inc["id"].lower()
        or query in inc["title"].lower()
        or query in inc["service"].lower()
        or query in inc["sample_log"].lower()
    ]
    return {"incidents": filtered}


@app.get("/history")
def get_history():
    return {"history": HISTORY}


@app.post("/diagnose")
@limiter.limit("10/minute")
def diagnose(request: Request, payload: DiagnoseRequest):
    matched = match_incident(payload.error_log, payload.incident_id)
    runbook_text = load_runbook(matched["runbook"])

    result = {
        "id": f"DIAG-{len(HISTORY) + 1:03d}",
        "incident_id": matched["id"],
        "title": matched["title"],
        "service": matched["service"],
        "mode": payload.mode,
        "steps": [
            "Parsed incoming error log",
            f"Matched Azure/DevOps runbook: {matched['runbook']}",
            "Generated root-cause summary & copy-paste CLI fix",
        ],
        "diagnosis": runbook_text,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    HISTORY.insert(0, result)
    return result
