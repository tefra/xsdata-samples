from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDriverTripTimeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    DriverTripTime.
    """

    DRIVER_TRIP_TIME = "DriverTripTime"
