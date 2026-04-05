"""
Pydantic models for request/response validation.
These mirror the proposed Supabase schema from the PRD.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


# ── Enums ──────────────────────────────────────────────────────────────
class UserRole(str, Enum):
    DRIVER = "driver"
    PARTNER = "partner"
    ADMIN = "admin"


class QueueStatus(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"


class SlotStatus(str, Enum):
    AVAILABLE = "available"
    RESERVED = "reserved"
    OCCUPIED = "occupied"
    OFFLINE = "offline"


# ── Users ──────────────────────────────────────────────────────────────
class User(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    role: UserRole = UserRole.DRIVER
    name: str
    phone: Optional[str] = None
    stripe_customer_id: Optional[str] = None


# ── Vehicles ───────────────────────────────────────────────────────────
class Vehicle(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    user_id: UUID
    make: str
    model: str
    year: int
    vin: Optional[str] = None


# ── Garages ────────────────────────────────────────────────────────────
class Garage(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    owner_id: UUID
    name: str
    location_lat: float
    location_lng: float
    services_offered: list[str] = []


# ── Queue / Appointments ───────────────────────────────────────────────
class QueueEntry(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    garage_id: UUID
    vehicle_id: UUID
    status: QueueStatus = QueueStatus.PENDING
    eta_timestamp: Optional[datetime] = None
    position: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)


class QueueJoinRequest(BaseModel):
    garage_id: UUID
    vehicle_id: UUID


class QueueUpdateRequest(BaseModel):
    status: Optional[QueueStatus] = None
    eta_timestamp: Optional[datetime] = None


# ── Repair Approvals (Trust Engine) ────────────────────────────────────
class RepairApproval(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    appointment_id: UUID
    mechanic_notes: str
    image_url: Optional[str] = None
    claude_analysis_json: Optional[dict] = None
    cost: float
    user_approved: Optional[bool] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class RepairSubmitRequest(BaseModel):
    appointment_id: UUID
    mechanic_notes: str
    image_url: Optional[str] = None
    cost: float


class RepairApproveRequest(BaseModel):
    approved: bool


# ── EV Charging Slots ─────────────────────────────────────────────────
class EVSlot(BaseModel):
    id: int
    status: SlotStatus = SlotStatus.AVAILABLE
    charger_type: str = "CCS Combo"
    power_kw: int = 350
    reserved_by: Optional[UUID] = None
    reserved_until: Optional[datetime] = None


# ── Standard API Response ──────────────────────────────────────────────
class APIResponse(BaseModel):
    success: bool
    data: Optional[dict | list] = None
    error: Optional[str] = None
