from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.nuisance_facility_enumeration import (
    NuisanceFacilityEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NuisanceFacility:
    """
    Classification of Nuisance Facility type - Tpeg pti23.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: NuisanceFacilityEnumeration = field(
        default=NuisanceFacilityEnumeration.UNKNOWN
    )
