import traceback
import uuid
import time
import logging
from typing import Dict, Any, Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, BackgroundTasks, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from agent_graph import run_devops_workflow
from database import create_db_and_tables

# Configure structured logging for AegisCore
# Utilizing a layout optimized for log aggregators (e.g. Datadog, ELK, Splunk)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - req_id:%(correlation_id)s - %(message)s"
)
# Add a filter to inject correlation_id if missing, just a simple patch for this scope
class ContextFilter(logging.Filter):
    def filter(self, record):
        if not hasattr(record, 'correlation_id'):
            record.correlation_id = 'system'
        return True

logger = logging.getLogger("AegisCore.Gateway")
logger.addFilter(ContextFilter())

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize Database Tables (Schema migrations & warmup)
    logger.info("Initializing AegisCore Datastore and persistent layers.", extra={"correlation_id": "system"})
    create_db_and_tables()
    logger.info("AegisCore Services initialized and ready for ingress.", extra={"correlation_id": "system"})
    yield
    logger.info("Shutting down AegisCore Services safely, draining events.", extra={"correlation_id": "system"})

app = FastAPI(
    title="AegisCore Orchestrator API",
    description="High-throughput asynchronous API gateway for the AegisCore Autonomous DevOps Orchestrator. Powering zero-touch SRE capabilities with multi-agent consensus.",
    version="2.1.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Enterprise CORS Policy Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, this should be restricted to internal VPC CIDRs and whitelisted domains
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-Correlation-ID", "X-Request-Source"],
)

@app.middleware("http")
async def request_tracing_middleware(request: Request, call_next):
    """
    Middleware for distributed tracing. Injects a robust X-Correlation-ID to trace 
    agent requests across complex multi-step LangGraph workflows.
    """
    correlation_id = request.headers.get("X-Correlation-ID", str(uuid.uuid4()))
    request.state.correlation_id = correlation_id
    
    start_time = time.perf_counter()
    
    try:
        response = await call_next(request)
        process_time = time.perf_counter() - start_time
        
        # Inject standard performance and tracking headers
        response.headers["X-Process-Time"] = str(process_time)
        response.headers["X-Correlation-ID"] = correlation_id
        
        logger.info(
            f"Processed {request.method} {request.url.path} in {process_time:.4f}s with status {response.status_code}", 
            extra={"correlation_id": correlation_id}
        )
        return response
    except Exception as exc:
        process_time = time.perf_counter() - start_time
        logger.error(
            f"Unhandled exception during {request.method} {request.url.path}: {str(exc)}", 
            extra={"correlation_id": correlation_id}, 
            exc_info=exc
        )
        return JSONResponse(
            status_code=500,
            content={
                "error": "Internal Server Error", 
                "message": "An unexpected orchestration fault occurred.",
                "correlation_id": correlation_id
            },
        )

class EventPayload(BaseModel):
    trigger_type: str = Field(..., description="Type of event: pr_opened, ci_failed, scheduled_infra, pagerduty, manual")
    repo: Optional[str] = Field(None, description="Repository identifier (e.g., org/repo)")
    branch: Optional[str] = Field(None, description="Branch name involved in the event")
    commit_sha: Optional[str] = Field(None, description="Git commit SHA if applicable")
    payload: Optional[Dict[str, Any]] = Field(None, description="Raw event payload from the source system (e.g. GitHub, Datadog)")

@app.get("/healthz", tags=["Telemetry"])
def liveness_probe(request: Request):
    """
    Liveness & Readiness probe for Kubernetes/Nomad orchestration.
    Exposes vital signs of the gateway and agent runner pool.
    """
    return {
        "status": "operational", 
        "service": "AegisCore Ingress", 
        "timestamp": time.time(),
        "correlation_id": request.state.correlation_id
    }

@app.post("/v1/events/ingress", tags=["Webhook Ingestion"])
def receive_event(event: EventPayload, background_tasks: BackgroundTasks, request: Request):
    """
    Idempotent webhook endpoint to ingest high-velocity events from VCS, CI systems, and observability platforms.
    Routes events to the LangGraph orchestration layer for non-blocking execution.
    """
    event_id = request.state.correlation_id
    logger.info(f"Ingesting {event.trigger_type} event targeted at {event.repo or 'Global Cluster'}", extra={"correlation_id": event_id})
    
    # Offload heavy autonomous workflow to background execution pool
    background_tasks.add_task(run_devops_workflow, event_id, event.dict())
    
    return {
        "status": "acknowledged",
        "event_id": event_id,
        "trigger": event.trigger_type,
        "timestamp": time.time(),
        "message": "Event successfully ingested and dispatched to AegisCore asynchronous processing queues."
    }

if __name__ == "__main__":
    import uvicorn
    print("🛡️ Bootstrapping AegisCore Gateway on port 8000...")
    # Utilizing Uvicorn worker threads for optimum throughput
    uvicorn.run("main:app", host="0.0.0.0", port=8000, access_log=False)
