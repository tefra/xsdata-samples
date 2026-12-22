from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_1 import Extensions1
from siri.models.facility_location_structure import FacilityLocationStructure
from siri.models.facility_ref import FacilityRef
from siri.models.facility_status_enumeration import FacilityStatusEnumeration
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedFacilityStructure:
    """
    Type for information about a FACILITY affected by an SITUATION. (since
    SIRI 2.0).

    :ivar facility_ref:
    :ivar start_stop_point_ref: Identifier of stop point at which
        availability first applies.
    :ivar end_stop_point_ref: Identifier of stop point at which
        availability last applies.
    :ivar facility_name: Name of FACILITY.
    :ivar facility_location: Location of facility in the form of point
        coordinates or a Transmodel object, e.g. STOP PLACE.
    :ivar facility_status: Status of Facility
    :ivar extensions:
    """

    facility_ref: FacilityRef | None = field(
        default=None,
        metadata={
            "name": "FacilityRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    start_stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "StartStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    end_stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "EndStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "FacilityName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_location: FacilityLocationStructure | None = field(
        default=None,
        metadata={
            "name": "FacilityLocation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_status: list[FacilityStatusEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "FacilityStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: list[Extensions1] = field(
        default_factory=list,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
