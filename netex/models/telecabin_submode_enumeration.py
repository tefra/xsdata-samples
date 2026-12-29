from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TelecabinSubmodeEnumeration(StrEnum):
    """
    Values for Telecabin MODEs of TRANSPORT: TPEG pti_table_09,
    col_table_14.

    Attributes:
        UNKNOWN:
        UNDEFINED:
        TELECABIN: A telecabin or gondola has lots of small cabins.
        CABLE_CAR: A cable car has one or two large cabins that make
            alternating journeys up and down.
        LIFT: Lift is a vertical (or sometimes slanting) elevator with a
            lift cage, usually in a building. It excludes ski lifts and
            other cableways.
        CHAIR_LIFT:
        DRAG_LIFT:
        PATERNOSTER: A paternoster lift is a vertical passenger lift
            which consists of a chain of open compartments that
            passengers step into as it passes. +v2.0
        TELECABIN_LINK: A telecabin connecting two points with no or
            little vertical difference.
    """

    UNKNOWN = "unknown"
    UNDEFINED = "undefined"
    TELECABIN = "telecabin"
    CABLE_CAR = "cableCar"
    LIFT = "lift"
    CHAIR_LIFT = "chairLift"
    DRAG_LIFT = "dragLift"
    PATERNOSTER = "paternoster"
    TELECABIN_LINK = "telecabinLink"
