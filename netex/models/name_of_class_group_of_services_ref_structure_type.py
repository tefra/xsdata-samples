from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGroupOfServicesRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GroupOfServices.
    """

    GROUP_OF_SERVICES = "GroupOfServices"
