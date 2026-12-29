from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SeatAllocationMethodEnumeration(StrEnum):
    """
    Allowed values for Seat Allocation Method.

    Attributes:
        AUTO_ASSIGNED: A seat will be assigned automatically by an
            algorithm.
        SEAT_MAP: The passenger may choose a specific seat from the
            available seats.
        OPEN_SEATING: It is not possible to reserve a specific seat.
        MANUAL_ASSIGNMENT: Seat is assigned by operator or retailer
            staff.
    """

    AUTO_ASSIGNED = "autoAssigned"
    SEAT_MAP = "seatMap"
    OPEN_SEATING = "openSeating"
    MANUAL_ASSIGNMENT = "manualAssignment"
