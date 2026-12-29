from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassServicePatternRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ServicePattern.
    """

    SERVICE_PATTERN = "ServicePattern"
