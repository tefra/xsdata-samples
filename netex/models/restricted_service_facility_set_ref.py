from __future__ import annotations

from dataclasses import dataclass

from .restricted_service_facility_set_ref_structure import (
    RestrictedServiceFacilitySetRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RestrictedServiceFacilitySetRef(
    RestrictedServiceFacilitySetRefStructure
):
    """
    Reference to a restricted SERVICE FACILITY SET.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
