"""Parcel pricing, delivery tracking and hub management for VPS."""

import math
import re
from collections import Counter


class InvalidStatusError(Exception):
    """The requested change is unavailable in the current parcel status."""


# AI-assisted (ChatGPT Codex)
class Parcel:
    """Hold common booking information and track delivery progress."""

    service = None
    _next_status = {
        "BOOKED": "IN_TRANSIT",
        "IN_TRANSIT": "OUT_FOR_DELIVERY",
        "OUT_FOR_DELIVERY": "DELIVERED",
    }

    def __init__(self, parcel_id, sender, destination, weight_kg):
        if not isinstance(parcel_id, str) or not re.fullmatch(r"VPS[0-9]{4}", parcel_id):
            raise ValueError("Parcel ID must be VPS followed by exactly four digits")
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty")
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty")
        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError("Weight must be a number")
        if not 0 < weight_kg <= 30:
            raise ValueError("Weight must be greater than 0 and at most 30 kg")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = [self.status]

    def billable_kg(self):
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        raise NotImplementedError("Choose a parcel service to calculate the charge")

    def _change_status(self, status):
        self.status = status
        self.history.append(status)

    def advance(self):
        if self.status not in self._next_status:
            raise InvalidStatusError(f"Cannot advance a {self.status} parcel")
        self._change_status(self._next_status[self.status])

    def mark_returned(self):
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(f"Cannot return a {self.status} parcel")
        self._change_status("RETURNED")

    def to_dict(self):
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge(),
        }

    def __repr__(self):
        return (f"{type(self).__name__}({self.parcel_id!r}, {self.destination!r}, "
                f"{self.weight_kg} kg, {self.status})")


# AI-assisted (ChatGPT Codex)
class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


# AI-assisted (ChatGPT Codex)
class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


# AI-assisted (ChatGPT Codex)
class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25


# AI-assisted (ChatGPT Codex)
_SERVICES = {cls.service: cls for cls in (StandardParcel, ExpressParcel, FragileParcel)}


def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create a parcel from a service name with optional surrounding spaces."""
    key = service.strip().lower() if isinstance(service, str) else ""
    if key not in _SERVICES:
        raise ValueError(f"Unknown service: {service}")
    return _SERVICES[key](parcel_id, sender, destination, weight_kg)
