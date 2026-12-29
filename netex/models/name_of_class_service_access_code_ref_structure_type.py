from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassServiceAccessCodeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ServiceAccessCode.
    """

    SERVICE_ACCESS_CODE = "ServiceAccessCode"
