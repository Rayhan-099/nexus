"""
Queue Router — Zero-Wait Live Queue (Domain A)
Car wash and general service queue management.
"""

from datetime import datetime, timedelta
from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException

from models import (
    APIResponse,
    QueueEntry,
    QueueJoinRequest,
    QueueStatus,
    QueueUpdateRequest,
)

router = APIRouter()

# ── In-memory store (swap for Supabase in production) ──────────────────
_queue: list[dict] = [
    {
        "id": str(uuid4()),
        "garage_id": "11111111-1111-1111-1111-111111111111",
        "vehicle_id": "aaaa-bbbb-cccc-dddd",
        "status": "pending",
        "eta_timestamp": (datetime.utcnow() + timedelta(minutes=10)).isoformat(),
        "position": 1,
        "car": "Tesla Model S Plaid",
        "client": "Marcus Vane",
    },
    {
        "id": str(uuid4()),
        "garage_id": "11111111-1111-1111-1111-111111111111",
        "vehicle_id": "eeee-ffff-0000-1111",
        "status": "active",
        "eta_timestamp": (datetime.utcnow() + timedelta(minutes=25)).isoformat(),
        "position": 2,
        "car": "Porsche Taycan Turbo S",
        "client": "Elena Rodriguez",
    },
]


@router.get("/", response_model=APIResponse)
async def list_queue():
    """List all queue entries."""
    return APIResponse(success=True, data=_queue)


@router.post("/join", response_model=APIResponse)
async def join_queue(req: QueueJoinRequest):
    """Add a vehicle to the live queue."""
    position = len(_queue) + 1
    eta = datetime.utcnow() + timedelta(minutes=position * 12)
    entry = {
        "id": str(uuid4()),
        "garage_id": str(req.garage_id),
        "vehicle_id": str(req.vehicle_id),
        "status": "pending",
        "eta_timestamp": eta.isoformat(),
        "position": position,
    }
    _queue.append(entry)
    return APIResponse(success=True, data=entry)


@router.patch("/{entry_id}", response_model=APIResponse)
async def update_queue_entry(entry_id: str, req: QueueUpdateRequest):
    """Update a queue entry's status or ETA."""
    for entry in _queue:
        if entry["id"] == entry_id:
            if req.status:
                entry["status"] = req.status.value
            if req.eta_timestamp:
                entry["eta_timestamp"] = req.eta_timestamp.isoformat()
            return APIResponse(success=True, data=entry)
    raise HTTPException(status_code=404, detail="Queue entry not found")
