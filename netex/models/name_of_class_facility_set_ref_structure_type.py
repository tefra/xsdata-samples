from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFacilitySetRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FacilitySet.
    """

    RESTRICTED_SERVICE_FACILITY_SET = "RestrictedServiceFacilitySet"
    SERVICE_FACILITY_SET = "ServiceFacilitySet"
    SITE_FACILITY_SET = "SiteFacilitySet"
