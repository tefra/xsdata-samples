from __future__ import annotations

from dataclasses import dataclass

from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UsageParameterRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a USAGE PARAMETER.
    """
