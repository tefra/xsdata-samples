from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.fare_class_facility_enumeration import (
    FareClassFacilityEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FareClassFacility:
    """
    Classification of FareClass Facility type - Tpeg pti23.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: FareClassFacilityEnumeration = field(
        default=FareClassFacilityEnumeration.UNKNOWN
    )
