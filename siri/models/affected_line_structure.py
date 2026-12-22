from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_line_without_stop_structure import (
    AffectedLineWithoutStopStructure,
)
from siri.models.affected_route_structure import AffectedRouteStructure
from siri.models.affected_section_structure import AffectedSectionStructure
from siri.models.affected_stop_place_without_line_structure import (
    AffectedStopPlaceWithoutLineStructure,
)
from siri.models.affected_stop_point_without_line_structure import (
    AffectedStopPointWithoutLineStructure,
)
from siri.models.direction_structure import DirectionStructure
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedLineStructure(AffectedLineWithoutStopStructure):
    """
    Information about the individual LINEs in the network that are affected
    by a SITUATION.

    If not explicitly overridden, modes and submodes will be defaulted to
    any values present (i) in the AffectedNetwork (ii) in the general
    context.

    :ivar origins: Restricts the affected scope to the specified origins
    :ivar destinations: Restricts the affected scope to the specified
        DESTINATIONs
    :ivar direction: DIRECTIONs affected.
    :ivar routes: Restricts the affected scope to the specified ROUTEs
    :ivar sections: Restricts the affected scope to the specified LINE
        SECTIONs
    :ivar stop_points: Restricts the affected scope to the specified
        SCHEDULED STOP POINTs
    :ivar stop_places: Restricts the affected scope to the specified
        STOP PLACEs
    :ivar extensions:
    """

    origins: list[AffectedStopPointWithoutLineStructure] = field(
        default_factory=list,
        metadata={
            "name": "Origins",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destinations: list[AffectedStopPointWithoutLineStructure] = field(
        default_factory=list,
        metadata={
            "name": "Destinations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    direction: list[DirectionStructure] = field(
        default_factory=list,
        metadata={
            "name": "Direction",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    routes: AffectedLineStructure.Routes | None = field(
        default=None,
        metadata={
            "name": "Routes",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    sections: AffectedLineStructure.Sections | None = field(
        default=None,
        metadata={
            "name": "Sections",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_points: AffectedLineStructure.StopPoints | None = field(
        default=None,
        metadata={
            "name": "StopPoints",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_places: AffectedLineStructure.StopPlaces | None = field(
        default=None,
        metadata={
            "name": "StopPlaces",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class Routes:
        """
        :ivar affected_route: Route affected by Situation.
        """

        affected_route: list[AffectedRouteStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedRoute",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class Sections:
        affected_section: list[AffectedSectionStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedSection",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class StopPoints:
        affected_stop_point: list[AffectedStopPointWithoutLineStructure] = (
            field(
                default_factory=list,
                metadata={
                    "name": "AffectedStopPoint",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                },
            )
        )

    @dataclass(kw_only=True)
    class StopPlaces:
        affected_stop_place: list[AffectedStopPlaceWithoutLineStructure] = (
            field(
                default_factory=list,
                metadata={
                    "name": "AffectedStopPlace",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                },
            )
        )
