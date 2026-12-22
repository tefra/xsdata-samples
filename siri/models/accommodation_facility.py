from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accommodation_facility_enumeration import (
    AccommodationFacilityEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AccommodationFacility:
    """
    Classification of Accommodation Facility type - Tpeg pti23.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: AccommodationFacilityEnumeration = field(
        default=AccommodationFacilityEnumeration.UNKNOWN
    )
