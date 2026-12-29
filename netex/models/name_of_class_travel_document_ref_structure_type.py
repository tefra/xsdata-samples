from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTravelDocumentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TravelDocument.
    """

    SERVICE_ACCESS_CODE = "ServiceAccessCode"
    TRAVEL_DOCUMENT = "TravelDocument"
