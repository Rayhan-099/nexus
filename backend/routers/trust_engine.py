"""
Trust Engine Router — Verifiable Repairs (Domain B)
Photo upload, AI analysis, and cost approval flow.
"""

from datetime import datetime
from uuid import uuid4

from fastapi import APIRouter, HTTPException

from models import (
    APIResponse,
    RepairApproveRequest,
    RepairSubmitRequest,
)

router = APIRouter()

# ── In-memory store ───────────────────────────────────────────────────
_repairs: list[dict] = [
    {
        "id": str(uuid4()),
        "appointment_id": "22222222-2222-2222-2222-222222222222",
        "mechanic_notes": "Brake pads worn to 10% remaining. Metal-on-metal contact detected.",
        "image_url": None,
        "claude_analysis_json": {
            "part": "Front Brake Pads",
            "wear_level": "90%",
            "severity": "Critical",
            "estimated_cost": 512.00,
            "recommendation": "Immediate replacement required",
        },
        "cost": 512.00,
        "user_approved": None,
        "created_at": datetime.utcnow().isoformat(),
    }
]


@router.get("/", response_model=APIResponse)
async def list_repairs():
    """List all repair approval requests."""
    return APIResponse(success=True, data=_repairs)


@router.post("/", response_model=APIResponse)
async def submit_repair(req: RepairSubmitRequest):
    """Submit a new repair for AI analysis."""
    repair = {
        "id": str(uuid4()),
        "appointment_id": str(req.appointment_id),
        "mechanic_notes": req.mechanic_notes,
        "image_url": req.image_url,
        "claude_analysis_json": None,  # Would be populated by Inngest + Claude
        "cost": req.cost,
        "user_approved": None,
        "created_at": datetime.utcnow().isoformat(),
    }
    _repairs.append(repair)
    return APIResponse(success=True, data=repair)


@router.patch("/{repair_id}/approve", response_model=APIResponse)
async def approve_repair(repair_id: str, req: RepairApproveRequest):
    """Approve or decline a repair cost."""
    for repair in _repairs:
        if repair["id"] == repair_id:
            repair["user_approved"] = req.approved
            return APIResponse(success=True, data=repair)
    raise HTTPException(status_code=404, detail="Repair not found")
