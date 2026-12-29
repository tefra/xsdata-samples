from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSiteFacilitySetRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SiteFacilitySet.
    """

    SITE_FACILITY_SET = "SiteFacilitySet"
