from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RoadVehicleModeEnumeration(StrEnum):
    """
    Allowed values for MODES of Public Transport applicable to timetabled
    public transport.
    """

    BUS = "bus"
    COACH = "coach"
    TROLLEY_BUS = "trolleyBus"
    TRAM = "tram"
