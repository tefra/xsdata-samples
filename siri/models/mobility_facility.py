from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.mobility_facility_enumeration import (
    MobilityFacilityEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MobilityFacility:
    """
    Classification of Mobility Facility type - Tpeg pti23.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: MobilityFacilityEnumeration = field(
        default=MobilityFacilityEnumeration.UNKNOWN
    )
