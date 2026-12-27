# AegisOps — AI-Assisted Azure, AKS & Terraform Troubleshooting Copilot

AegisOps is a lightweight, cost-effective ($0/month demo mode) DevOps troubleshooting copilot built to diagnose common Azure Kubernetes Service (AKS), Key Vault, Network Security Group (NSG), and Terraform incidents using structured runbooks.

## Architecture & Tech Stack
- **Backend:** Python 3.12, FastAPI, Pydantic, SlowAPI (rate limiting: 10 req/min on `/diagnose`)
- **Frontend:** Responsive HTML/CSS/JS Dashboard (`frontend/src/index.html`)
- **Runbooks:** Markdown knowledge base (`runbooks/`) covering AKS ImagePullBackOff, CrashLoopBackOff (OOMKilled), Key Vault 403, NSG blocked ports, and Terraform state locks
- **Containerization:** Docker & Docker Compose (`backend/Dockerfile`, `frontend/Dockerfile`, `docker-compose.yml`)
- **Infrastructure as Code (IaC):** Terraform (`terraform/`) targeting Azure Container Apps with `min_replicas = 0` (scale-to-zero)

## Quick Start (Local)
- Install dependencies: `python -m pip install -r backend/requirements.txt`
- Start servers: `python -m uvicorn backend.app.main:app --port 8000 &` and `python -m http.server 3000 --directory frontend/src`
- Open `[http://127.0.0.1:3000](http://127.0.0.1:3000)` in your browser

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Returns API status, mode (`demo`), and UTC timestamp |
| `GET` | `/incidents` | Lists the 5 sample Azure/AKS/Terraform incidents (`INC-101`–`INC-105`) |
| `GET` | `/history` | Returns past diagnoses from the current session |
| `POST` | `/diagnose` | Matches an error log to a runbook and returns root cause + CLI fix (rate limited) |

## Complete Step-by-Step Build Log
1. **Scaffold project structure:** Created `backend/app`, `frontend/src`, `runbooks`, `terraform`, and placeholder files.
2. **Author dependencies & runbooks:** Populated `backend/requirements.txt` (5 lines) and 5 Markdown runbooks (6 lines each; 35 lines total).
3. **Implement FastAPI backend:** Built `backend/app/main.py` (146 lines) with CORS, `slowapi` rate limiting, incident matching, and runbook loading.
4. **Install & debug Python runtime:** Installed dependencies under Python 3.12; resolved `ModuleNotFoundError: No module named fastapi` by running `python -m uvicorn backend.app.main:app --reload --port 8000`.
5. **Verify `GET` endpoints:** Tested `/health` and `/incidents` locally via `curl` — both returned `200 OK`.
6. **Verify `POST /diagnose`:** Sent `INC-101` payload via `curl` and confirmed `DIAG-001` matched `aks-imagepullbackoff.md` (`200 OK`).
7. **Build frontend dashboard:** Created `frontend/src/index.html` (217 lines) with dark-mode UI, live API status badge, clickable incident cards, and error log diagnosis view.
8. **Serve locally:** Started FastAPI on `:8000` and Python HTTP server on `:3000`.
9. **End-to-end browser verification:** Opened `[http://127.0.0.1:3000](http://127.0.0.1:3000)`, verified green `API Online • DEMO MODE` badge, selected `INC-101`, and ran diagnosis returning `DIAG-001` with CLI fix and YAML patch.
10. **Containerize:** Created `backend/Dockerfile` (12 lines), `frontend/Dockerfile` (3 lines), and `docker-compose.yml` (18 lines).
11. **Provisioning IaC:** Created `terraform/providers.tf` (13 lines), `terraform/variables.tf` (23 lines), `terraform/main.tf` (80 lines), and `terraform/outputs.tf` (9 lines) for Azure Container Apps scale-to-zero (`min_replicas = 0`).
12. **Documentation:** Added `.env.example` and this `README.md`.
