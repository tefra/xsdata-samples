from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPassengerAtStopTimeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PassengerAtStopTime.
    """

    PASSENGER_AT_STOP_TIME = "PassengerAtStopTime"
