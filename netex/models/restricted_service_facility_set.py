from __future__ import annotations

from dataclasses import dataclass, field

from .restricted_service_facility_set_version_structure import (
    RestrictedServiceFacilitySetVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RestrictedServiceFacilitySet(
    RestrictedServiceFacilitySetVersionStructure
):
    """
    Restricted Service FACILITY.

    The restriction can be an AvailabilityCondition and/or a From - To
    relation. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
