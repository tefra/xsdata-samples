from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.retail_facility_enumeration import RetailFacilityEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RetailFacility:
    """
    Classification of Retail Facility.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: RetailFacilityEnumeration = field(
        default=RetailFacilityEnumeration.UNKNOWN
    )
