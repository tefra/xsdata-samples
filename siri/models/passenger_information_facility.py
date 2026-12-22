from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.passenger_information_facility_enumeration import (
    PassengerInformationFacilityEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PassengerInformationFacility:
    """
    Classification of PassengerInfo Facility type - Tpeg pti23.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: PassengerInformationFacilityEnumeration = field(
        default=PassengerInformationFacilityEnumeration.UNKNOWN
    )
