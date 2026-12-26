from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.line_direction_structure import LineDirectionStructure
from siri.models.line_ref_structure import LineRefStructure
from siri.models.location_structure import LocationStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.service_feature_ref import ServiceFeatureRef
from siri.models.service_feature_structure import ServiceFeatureStructure
from siri.models.stop_area_ref_structure import StopAreaRefStructure
from siri.models.stop_point_ref_structure import StopPointRefStructure
from siri.models.timing_point import TimingPoint

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AnnotatedStopPointStructure:
    """
    View of a SCHEDULED STOP POINT description.

    :ivar stop_point_ref: Identifier of the stop.
    :ivar timing_point:
    :ivar monitored: Whether real-time data is available for the stop.
        Default is 'true'. Detail level is 'normal'.
    :ivar stop_name: Name of SCHEDULED STOP POINT. Detail level is
        'normal'. (Unbounded since SIRI 2.0)
    :ivar stop_area_ref: Identifier of the STOP AREA to which SCHEDULED
        STOP POINT belongs. +SIRI.v2.0
    :ivar features: Service features of stop. Detail level is 'full'
    :ivar lines: LINEs that use stop. Detail level is 'full'
    :ivar location: Coordinates to use to show stop as a point on map.
        Detail level is 'normal'.+SIRI.v2.0
    :ivar url: Web page associated with Stop. Detail level is
        'full'+SIRI.v2.0
    """

    stop_point_ref: StopPointRefStructure = field(
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    timing_point: TimingPoint | None = field(
        default=None,
        metadata={
            "name": "TimingPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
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
    stop_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "StopName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_area_ref: StopAreaRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopAreaRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    features: AnnotatedStopPointStructure.Features | None = field(
        default=None,
        metadata={
            "name": "Features",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    lines: AnnotatedStopPointStructure.Lines | None = field(
        default=None,
        metadata={
            "name": "Lines",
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
    url: str | None = field(
        default=None,
        metadata={
            "name": "Url",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class Features:
        service_feature_or_service_feature_ref: list[
            ServiceFeatureStructure | ServiceFeatureRef
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "ServiceFeature",
                        "type": ServiceFeatureStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "ServiceFeatureRef",
                        "type": ServiceFeatureRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class Lines:
        line_ref_or_line_direction: list[
            LineRefStructure | LineDirectionStructure
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "LineRef",
                        "type": LineRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "LineDirection",
                        "type": LineDirectionStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
            },
        )
