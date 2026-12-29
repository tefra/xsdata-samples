from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LuggageServiceFacilityEnumeration(StrEnum):
    """
    Allowed values for Luggage Service Facility.
    """

    OTHER = "other"
    LEFT_LUGGAGE = "leftLuggage"
    PORTERAGE = "porterage"
    FREE_TROLLEYS = "freeTrolleys"
    PAID_TROLLEYS = "paidTrolleys"
    COLLECT_AND_DELIVER_TO_STATION = "collectAndDeliverToStation"
    BAGGAGE_CHECK_IN_CHECK_OUT = "baggageCheckInCheckOut"
