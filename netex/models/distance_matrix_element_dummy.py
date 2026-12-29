from __future__ import annotations

from dataclasses import dataclass

from .priceable_object_version_structure import PriceableObjectVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DistanceMatrixElementDummy(PriceableObjectVersionStructure):
    """
    Dummy SERVICE JOURNEY supertype.
    """

    class Meta:
        name = "DistanceMatrixElement_Dummy"
        namespace = "http://www.netex.org.uk/netex"
