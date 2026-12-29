from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassUsageParameterPriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    UsageParameterPrice.
    """

    USAGE_PARAMETER_PRICE = "UsageParameterPrice"
