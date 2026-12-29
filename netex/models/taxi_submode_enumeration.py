from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TaxiSubmodeEnumeration(StrEnum):
    """
    Values for Taxi MODEs of TRANSPORT: TPEG pti_table_11.

    Attributes:
        UNKNOWN:
        UNDEFINED: Undefined / other than any of the available types.
        COMMUNAL_TAXI:
        CHARTER_TAXI: +v1.1
        WATER_TAXI:
        RAIL_TAXI:
        BIKE_TAXI: Bike taxi (other than cycleRickshaw, +v1.2.2).
        BLACK_CAB:
        MINI_CAB:
        APP_TAXI: +v1.2.2
        FIACRE: +v1.2.2
        RICKSHAW: +v1.2.2
        CYCLE_RICKSHAW: +v1.2.2
        ALL_TAXI_SERVICES:
    """

    UNKNOWN = "unknown"
    UNDEFINED = "undefined"
    COMMUNAL_TAXI = "communalTaxi"
    CHARTER_TAXI = "charterTaxi"
    WATER_TAXI = "waterTaxi"
    RAIL_TAXI = "railTaxi"
    BIKE_TAXI = "bikeTaxi"
    BLACK_CAB = "blackCab"
    MINI_CAB = "miniCab"
    APP_TAXI = "appTaxi"
    FIACRE = "fiacre"
    RICKSHAW = "rickshaw"
    CYCLE_RICKSHAW = "cycleRickshaw"
    ALL_TAXI_SERVICES = "allTaxiServices"
