from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareContractEntryRefStructureType(StrEnum):
    OFFERED_TRAVEL_SPECIFICATION = "OfferedTravelSpecification"
    REQUESTED_TRAVEL_SPECIFICATION = "RequestedTravelSpecification"
    SALES_TRANSACTION = "SalesTransaction"
    TRAVEL_SPECIFICATION = "TravelSpecification"
