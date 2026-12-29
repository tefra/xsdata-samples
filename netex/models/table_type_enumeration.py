from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TableTypeEnumeration(StrEnum):
    """
    Allowed values for Type of Table.

    Attributes:
        NONE: No table.
        FIXED_FLAT: Table is fixed horizontal in front of seat.
        FOLD_DOWN_FLAT: Table folds down to be horizontal in front of
            seat.
        SEAT_BACK_FOLDING: Table folds down from seat back in front.
        ARM_REST_FOLDING: Table folds out from arm rest.
        SEAT_CLIPON: Table clips on to seat arm rests.
        OTHER: Other type of table.
        UNKNOWN: Unknown whether there is table.
    """

    NONE = "none"
    FIXED_FLAT = "fixedFlat"
    FOLD_DOWN_FLAT = "foldDownFlat"
    SEAT_BACK_FOLDING = "seatBackFolding"
    ARM_REST_FOLDING = "armRestFolding"
    SEAT_CLIPON = "seatClipon"
    OTHER = "other"
    UNKNOWN = "unknown"
