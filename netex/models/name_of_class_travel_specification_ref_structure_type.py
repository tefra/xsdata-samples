from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTravelSpecificationRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TravelSpecification.
    """

    OFFERED_TRAVEL_SPECIFICATION = "OfferedTravelSpecification"
    REQUESTED_TRAVEL_SPECIFICATION = "RequestedTravelSpecification"
    TRAVEL_SPECIFICATION = "TravelSpecification"
