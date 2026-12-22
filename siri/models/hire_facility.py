from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.hire_facility_enumeration import HireFacilityEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class HireFacility:
    """
    Classification of Hire Facility.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: HireFacilityEnumeration = field(
        default=HireFacilityEnumeration.UNKNOWN
    )
