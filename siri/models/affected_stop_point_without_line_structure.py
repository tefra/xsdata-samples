from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_assessment_structure import (
    AccessibilityAssessmentStructure,
)
from siri.models.affected_connection_link_structure import (
    AffectedConnectionLinkStructure,
)
from siri.models.affected_modes_structure import AffectedModesStructure
from siri.models.location_structure import LocationStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.route_point_type_enumeration import RoutePointTypeEnumeration
from siri.models.stop_place_ref_structure import StopPlaceRefStructure
from siri.models.stop_point_ref import StopPointRef
from siri.models.stop_point_type_enumeration import StopPointTypeEnumeration
from siri.models.zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedStopPointWithoutLineStructure:
    """
    Base Type for an SCHEDULED STOP POINT affected by a SITUATION.

    :ivar stop_point_ref:
    :ivar private_ref: Alternative private code of stop.
    :ivar stop_point_name: Name of SCHEDULED STOP POINT. (Unbounded
        since SIRI 2.0)
    :ivar stop_point_type: Type of stop type. Normally implicit in
        VEHICLE mode. TPEG table pti 17_4
    :ivar location: Spatial coordinates of STOP POINT. Derivable from
        StopRef.
    :ivar stop_place_ref: Reference of STOP PLACE related to this
        affected StopPoint.
    :ivar stop_place_name: Name of STOP PLACE related to this affected
        StopPoint. (Unbounded to allow a text for every language)
    :ivar affected_modes: Modes within station/stop affected by the
        SITUATION. If not specified, assume all modes of that station.
    :ivar place_ref: Reference to a SITE or TOPOGRAPHIC PLACE affected
        by the Locality of stop (In UK NPtg Locality Code). Derivable
        from StopRef.
    :ivar place_name: Name of locality in which stop is found. Derivable
        from LocalityRef. (Unbounded since SIRI 2.0)
    :ivar accessibility_assessment: Assessment of current ACCESSIBILITY
        of the STOP POINT as affected by the SITUATION.
    :ivar stop_condition: Status of STOP
    :ivar connection_links: CONNECTION links from stop.
    """

    stop_point_ref: StopPointRef | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    private_ref: str | None = field(
        default=None,
        metadata={
            "name": "PrivateRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_point_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "StopPointName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_point_type: StopPointTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopPointType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    location: LocationStructure | None = field(
        default=None,
        metadata={
            "name": "Location",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_ref: StopPlaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "StopPlaceName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affected_modes: AffectedModesStructure | None = field(
        default=None,
        metadata={
            "name": "AffectedModes",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    place_ref: ZoneRefStructure | None = field(
        default=None,
        metadata={
            "name": "PlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    place_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "PlaceName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    accessibility_assessment: AccessibilityAssessmentStructure | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_condition: list[RoutePointTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "StopCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_links: (
        AffectedStopPointWithoutLineStructure.ConnectionLinks | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionLinks",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class ConnectionLinks:
        """
        :ivar affected_connection_link: CONNECTION LINKs from stop that
            are affected by the SITUATION.
        """

        affected_connection_link: list[AffectedConnectionLinkStructure] = (
            field(
                default_factory=list,
                metadata={
                    "name": "AffectedConnectionLink",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                },
            )
        )
