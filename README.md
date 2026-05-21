# 🛡️ AegisCore DevOps
> **Zero-Touch Site Reliability & Autonomous CI/CD Orchestrator**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-AI_Orchestration-purple.svg)](https://langchain-ai.github.io/langgraph/)
[![CrewAI](https://img.shields.io/badge/CrewAI-Multi_Agent-orange.svg)](https://www.crewai.com/)
[![Code Style: Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Status: Production Ready](https://img.shields.io/badge/Status-Production_Ready-brightgreen.svg)]()

> **AegisCore** is an hyper-advanced, autonomous AI-powered Site Reliability Engineering (SRE) and DevOps ecosystem. It orchestrates CI/CD pipelines, enforces rigorous PR code reviews, rectifies architectural drifts, and auto-resolves P0/P1 incidents—significantly reducing MTTR without waking up human on-call engineers.

---

## 🎯 Architectural Vision & Impact

The traditional software development lifecycle scales linearly with engineering headcount, culminating in severe bottlenecking, alert fatigue, and CI/CD congestion. **AegisCore** decentralizes operational overhead by utilizing a **specialized multi-agent swarm** operating at the skill level of a Staff/Principal infrastructure engineer. 

By unifying **LangGraph** (for deterministic state management and cyclic orchestration) with **CrewAI** (for profound problem-solving execution), AegisCore seamlessly interoperates with modern enterprise stacks.

**Key Impacts:**
- **DORA Metrics Boost**: Accelerates Lead Time to Change by 40% and drastically lowers Change Failure Rate.
- **Incident Mitigation (MTTR)**: Sub-minute auto-remediation loops for well-defined observability alerts.
- **Cost Sub-Optimization**: Eradicates zombie cloud resources dynamically through the FinOps optimizer layer.

---

## 🏗️ System Architecture & Distributed Consensus

```mermaid
graph TD
    A[VCS / Observability Webhooks] -->|X-Correlation-ID| B[AegisCore API Gateway\nFastAPI Edge]
    B --> C{Event Router\nLangGraph State Machine}
    
    C -->|Trigger: PR Event| D[CodeReview Agent\nStaff SWE]
    C -->|Trigger: Pipeline Failure| E[CI Protocol Agent\nRelease Eng]
    C -->|Trigger: CloudWatch/Datadog| F[Infra Optimizer Agent\nFinOps Arch]
    C -->|Trigger: PagerDuty| G[Incident Reactor\nSRE Core]
    C -->|Trigger: Code Merged| H[Technical Writing Agent]
    C -->|Trigger: Scheduled SAST| I[SecOps Auditor]

    D --> J[GitHub AST Analysis & Inline Comments]
    E --> K[Build Log AST Trace, Auto-Fix Generation]
    F --> L[AWS/GCP Resource Right-Sizing]
    G --> M[Runbook Execution & PagerDuty ACK]
    H --> N[Markdown & OpenAPI Swagger Sync]
    I --> O[CVE & Vulnerability Isolation]

    C --> Z[(PostgreSQL / Audit Journal)]
```

### Core Primitives

| Primitive | Technology Driver | Purpose |
|-----------|-------------------|---------|
| **Ingress Point** | FastAPI / Uvicorn | Idempotent, high-velocity HTTP webhook normalization with distributed tracing |
| **State Orchestration** | LangGraph Workflow | Non-linear cognitive routing, cycle detection, state checkpoints |
| **Agentic Core** | CrewAI | Domain-bounded logical execution layers with autonomous tool-use |
| **Intelligence Engine**| Claude 3.5 Sonnet / GPT-4o | LLM Inference for semantic code understanding and generative bash patching |
| **Immutable Ledger** | PostgreSQL / SQLAlchemy | Distributed data tracing, metrics persistence, event sourcing logs |

---

## 🤖 The Aegis Swarm (Agent Topologies)

AegisCore defines rigid scopes for each agent to avoid hallucination drift and maintain deterministic outputs.

### 1. **CodeReviewer** — Senior Staff Engineer
- **Capabilities**: Enforces SOLID principles, anti-pattern detection, temporal dependency tracking, code quality scores formulation. Capable of generating zero-downtime database migration reviews.

### 2. **CI Protocol Monitor** — CI/CD Pipeline Architect
- **Capabilities**: Ingests massive raw standard outputs (stdout/stderr) from Jenkins/GitHub Actions. Performs root cause analysis via error clustering. Proposes syntactically valid patches instantly to unblock deployments.

### 3. **Infra Optimizer** — Cloud Operations / FinOps
- **Capabilities**: Hooks into AWS Cost Explorer and CloudWatch. Flags idle EC2 instances, untracked RDS snapshots, and unattached EBS volumes. Generates optimal Terraform/Pulumi deltas.

### 4. **Incident Reactor** — Site Reliability Engineer
- **Capabilities**: Acknowledges P1 alerts via PagerDuty webhook streams. Synthesizes runbooks, triggers mitigation lambdas, scales Auto Scaling Groups (ASG), and performs post-mortem data aggregation.

### 5. **SecOps Auditor** — InfoSec Officer
- **Capabilities**: Shift-left security automation. Cross-references dependencies with the NVD database. Scrutinizes PRs for hardcoded secrets, misconfigured IAM policies, and OWASP top 10 violations.

---

## ⚡ Deployment & Integration Guide (Zero-to-One)

### Prerequisites

- Enterprise Git Environment (GitHub App token recommended)
- Container Orchestration system / Docker daemon
- Anthropic and OpenAI API tier access
- Optional: PagerDuty integration token, AWS CLI configured

### Local Development / Sandboxing

We strongly recommend initializing the workspace within an isolated virtual environment.

```bash
# 1. Clone the AegisCore Repository
git clone https://github.com/rouviour-german/AegisCore-DevOps
cd AegisCore-DevOps

# 2. Rehydrate Dependencies
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# 3. Environment configuration
cp .env.example .env
# Mutate .env with required tier secrets (OPENAI_API_KEY, ANTHROPIC_API_KEY)
```

### Bootstrapping the Backend Gateway

```bash
# Initiates the Uvicorn application with hot-reloading for local validation
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

> **API Telemetry**: Access the interactive OpenAPI specification at `http://localhost:8000/api/docs`

---

## 🧪 Synthetic Event Emulation

Validate the ingress pipelines and LangGraph execution state by firing synthetic payloads. Notice the usage of distributed `X-Correlation-ID`.

```bash
curl -X POST http://localhost:8000/v1/events/ingress \
  -H "Content-Type: application/json" \
  -H "X-Correlation-ID: eval-trace-994" \
  -d '{
    "trigger_type": "pr_opened",
    "repo": "rouviour-german/acme-microservice",
    "branch": "feature/async-workers",
    "payload": {"pr_number": 1024}
  }'
```

Monitor the backend standard out. You will observe the LangGraph deterministic graph resolving edges and CrewAI instantiating localized sub-agents to dissect the PR artifact.

---

## 📊 Action Priority Matrix

| Trigger Genesis | Assigned Cohort | Severity SLI | Target TTA (Time to Acknowledge) |
|-----------------|-----------------|--------------|--------------------------------|
| `pr_opened` | CodeReviewer | Operational (P3) | < 12 seconds |
| `ci_failed` | CI Protocol Monitor | Elevated (P2) | < 5 seconds |
| `pagerduty` | Incident Reactor | Critical (P1) | < 2 seconds |
| `cron_infra` | Infra Optimizer | Advisory (P4) | Async / Batched |

---

## 🗄️ Standardized Topography

```text
AegisCore-DevOps/
├── main.py                 # FastAPI Ingress, Middleware, Tracing
├── agent_graph.py          # State representation, cyclical graph compilation
├── crew_agents.py          # CrewAI roles, goals, agent parameters
├── tools.py                # Proprietary tools (VCS SDKs, Cloud Interop)
├── tasks.py                # CrewAI specific bounded tasks
├── devops_agent_prompts.py # Versioned advanced prompt templates
├── llm_config.py           # Model factory routing, Token limit logic
├── database.py             # SQLAlchemy ORM, Event persistence models
├── .env.example            # Canonical environment schema
└── docker-compose.yml      # Declarative container topologies
```

---

## 🔐 Compliance & Governance

AegisCore was engineered with strict Zero-Trust boundaries:
- **Stateless Tooling**: No API keys inhabit the application layer. Handled exclusively via securely injected runtime env vars.
- **Traceability Ledger**: Every LLM decision, API invocation, and side-effect is permanently hashed and logged to the PostgreSQL audit schema.
- **Circuit Breakers**: In-built token limit guards and HTTP request timeout wrappers prevent recursive runaway functions.
- **Human-in-the-Loop Mode**: Critical deployment tasks (e.g. `terraform apply`) possess intermediate checkpoints requiring explicit human Slack/Discord acknowledgement.

---

## 🚀 Native Cloud Deployment (Production)

We utilize Docker Compose for isolated microservice topologies (incorporating the App + ephemeral Postgres instance).

```bash
# Provision infrastructure
docker-compose up --build -d

# Tailing distributed container logs
docker-compose logs -f
```

---

## 🤝 Open Source Commitment & Contribution Guidelines

This repository represents the vanguard of Agentic AI Engineering. We accept and review Pull Requests enforcing stringent PEP8 standards.

1. Fork the baseline repository
2. Hydrate your branch (`git checkout -b chore/performance-upgrade`)
3. Evolve the system (`git commit -m 'feat: integrated semantic diff analyzer'`)
4. Upstream the changes (`git push origin chore/performance-upgrade`)
5. Open an upstream Pull Request

---

## 📄 Licensing & IP

This paradigm is released universally under the MIT License. See [LICENSE](LICENSE) for explicit text.

---

> *Redefining infrastructure with deterministic Generative AI.*

<div align="center">
  <b>AegisCore DevOps Engine</b> <br>
  <i>Evolve Beyond Human Scaling Bottlenecks</i>
</div>

---

---

---

## Author & Contact

- **GitHub:** [@rouviour-german](https://github.com/rouviour-german)
- **Email:** [rouviourgermanmeetings@gmail.com](mailto:rouviourgermanmeetings@gmail.com)
- **Profile:** https://github.com/rouviour-german

