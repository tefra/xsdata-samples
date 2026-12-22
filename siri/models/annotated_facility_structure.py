from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.facility_ref import FacilityRef
from siri.models.facility_structure import FacilityStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AnnotatedFacilityStructure:
    """
    Summary information about Facility.

    Used in DISCOVERY.

    :ivar facility_ref:
    :ivar monitored: Whether real-time data is available for the stop.
        Default is 'true'.
    :ivar facility: Description of the facility (without its status)
    """

    facility_ref: FacilityRef = field(
        metadata={
            "name": "FacilityRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    monitored: bool | None = field(
        default=None,
        metadata={
            "name": "Monitored",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    facility: FacilityStructure | None = field(
        default=None,
        metadata={
            "name": "Facility",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
