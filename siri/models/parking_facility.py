from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.parking_facility_enumeration import ParkingFacilityEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ParkingFacility:
    """
    Classification of Access Facility.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: ParkingFacilityEnumeration = field()
