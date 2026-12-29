from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareContractEntryRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareContractEntry.
    """

    OFFERED_TRAVEL_SPECIFICATION = "OfferedTravelSpecification"
    REQUESTED_TRAVEL_SPECIFICATION = "RequestedTravelSpecification"
    SALES_TRANSACTION = "SalesTransaction"
    TRAVEL_SPECIFICATION = "TravelSpecification"
