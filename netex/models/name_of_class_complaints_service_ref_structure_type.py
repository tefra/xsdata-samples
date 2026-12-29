from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassComplaintsServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ComplaintsService.
    """

    COMPLAINTS_SERVICE = "ComplaintsService"
    CUSTOMER_SERVICE = "CustomerService"
