"""
EV Charging Router — Intelligent EV Charging (Domain C)
Slot management, reservations, and hardware status pinging.
"""

from datetime import datetime, timedelta
from uuid import UUID

from fastapi import APIRouter, HTTPException

from models import APIResponse, SlotStatus

router = APIRouter()

# ── In-memory EV slots ────────────────────────────────────────────────
_slots: list[dict] = [
    {"id": i, "status": "available", "charger_type": "CCS Combo", "power_kw": 350, "reserved_by": None, "reserved_until": None}
    for i in range(1, 9)
]
# Slot 7 is pre-reserved for the demo
_slots[6]["status"] = "reserved"
_slots[6]["reserved_by"] = "marcus-vane-uuid"
_slots[6]["reserved_until"] = (datetime.utcnow() + timedelta(minutes=30)).isoformat()


@router.get("/slots", response_model=APIResponse)
async def list_slots():
    """List all EV charging slots and their statuses."""
    return APIResponse(success=True, data=_slots)


@router.post("/reserve/{slot_id}", response_model=APIResponse)
async def reserve_slot(slot_id: int, user_id: str = "anonymous"):
    """Reserve an EV charging slot (15-min hold)."""
    for slot in _slots:
        if slot["id"] == slot_id:
            if slot["status"] != "available":
                raise HTTPException(status_code=400, detail=f"Slot {slot_id} is not available (current: {slot['status']})")
            slot["status"] = "reserved"
            slot["reserved_by"] = user_id
            slot["reserved_until"] = (datetime.utcnow() + timedelta(minutes=15)).isoformat()
            return APIResponse(success=True, data=slot)
    raise HTTPException(status_code=404, detail=f"Slot {slot_id} does not exist")


@router.post("/release/{slot_id}", response_model=APIResponse)
async def release_slot(slot_id: int):
    """Release an EV charging slot reservation."""
    for slot in _slots:
        if slot["id"] == slot_id:
            slot["status"] = "available"
            slot["reserved_by"] = None
            slot["reserved_until"] = None
            return APIResponse(success=True, data=slot)
    raise HTTPException(status_code=404, detail=f"Slot {slot_id} does not exist")
