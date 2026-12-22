from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.access_facility_enumeration import AccessFacilityEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AccessFacility:
    """
    Classification of Access Facility.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: AccessFacilityEnumeration = field(
        default=AccessFacilityEnumeration.UNKNOWN
    )
