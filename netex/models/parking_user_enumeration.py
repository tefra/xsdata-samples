from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ParkingUserEnumeration(StrEnum):
    """
    Allowed values for PARKING User types.

    Attributes:
        ALL_USERS:
        STAFF:
        VISITORS:
        CUSTOMERS: +v1.2.2
        GUESTS: +v1.2.2
        REGISTERED_DISABLED:
        IMPAIRED_MOBILITY: +v1.2.2
        REGISTERED:
        RENTAL:
        DOCTORS:
        RESIDENTS_WITH_PERMITS:
        RESERVATION_HOLDERS:
        EMERGENCY_SERVICES:
        TAXI: +v1.2.2
        VEHICLE_SHARING: +v1.2.2
        WOMEN: +v2.0
        FAMILIES: +v2.0
        OTHER:
        ALL:
    """

    ALL_USERS = "allUsers"
    STAFF = "staff"
    VISITORS = "visitors"
    CUSTOMERS = "customers"
    GUESTS = "guests"
    REGISTERED_DISABLED = "registeredDisabled"
    IMPAIRED_MOBILITY = "impairedMobility"
    REGISTERED = "registered"
    RENTAL = "rental"
    DOCTORS = "doctors"
    RESIDENTS_WITH_PERMITS = "residentsWithPermits"
    RESERVATION_HOLDERS = "reservationHolders"
    EMERGENCY_SERVICES = "emergencyServices"
    TAXI = "taxi"
    VEHICLE_SHARING = "vehicleSharing"
    WOMEN = "women"
    FAMILIES = "families"
    OTHER = "other"
    ALL = "all"
