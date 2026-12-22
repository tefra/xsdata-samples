from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.assistance_facility_enumeration import (
    AssistanceFacilityEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AssistanceFacility:
    """
    Classification of Assistance Facility.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: AssistanceFacilityEnumeration = field(
        default=AssistanceFacilityEnumeration.UNKNOWN
    )
