from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLeftLuggageServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    LeftLuggageService.
    """

    CUSTOMER_SERVICE = "CustomerService"
    LEFT_LUGGAGE_SERVICE = "LeftLuggageService"
