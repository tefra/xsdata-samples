from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SpotAffinityTypeEnumeration(StrEnum):
    """
    Allowed values for SpotAffinityType.

    Attributes:
        FACE_TO_FACE: Spot is facing another spot in the affinity.
        SIDE_BY_SIDE: Spot is next to another spot in the affinity.
        CONTIGUOUS_ROW: Spot is in a contiguous row making up the spots
            in the affinity.
        SHARED_TABLE: Spot is around a table.
        SEAT_BLOCK: Spot is around a table.
        LOWER_BERTHS: Spot is in a lower berth adjacent to another lower
            berth.
        SHARED_COMPARTMENT: Spot is in the same compartment as another
            spot.
        WHEELCHAIR_COMPANION_SEAT: Spot is a companion seat beside a
            wheelchair space.
        OTHER: Other affinity.
    """

    FACE_TO_FACE = "faceToFace"
    SIDE_BY_SIDE = "sideBySide"
    CONTIGUOUS_ROW = "contiguousRow"
    SHARED_TABLE = "sharedTable"
    SEAT_BLOCK = "seatBlock"
    LOWER_BERTHS = "lowerBerths"
    SHARED_COMPARTMENT = "sharedCompartment"
    WHEELCHAIR_COMPANION_SEAT = "wheelchairCompanionSeat"
    OTHER = "other"
