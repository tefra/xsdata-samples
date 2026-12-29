from __future__ import annotations

from dataclasses import dataclass

from .type_of_mobility_service_ref_structure import (
    TypeOfMobilityServiceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfMobilityServiceRef(TypeOfMobilityServiceRefStructure):
    """
    Reference to a TYPE OF MobilityService. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
