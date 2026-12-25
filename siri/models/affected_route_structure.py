from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_section_structure import AffectedSectionStructure
from siri.models.affected_stop_point_without_line_structure import (
    AffectedStopPointWithoutLineStructure,
)
from siri.models.direction_structure import DirectionStructure
from siri.models.extensions_1 import Extensions1
from siri.models.link_projection_structure import LinkProjectionStructure
from siri.models.route_link_ref_structure import RouteLinkRefStructure
from siri.models.route_ref_structure import RouteRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedRouteStructure:
    """
    An ordered list of MAPPING POINTs defining one single path through the
    road (or rail) Network.

    A ROUTE may pass through the same MAPPING POINT more than once.

    :ivar route_ref: Reference to a ROUTE affected by SITUATION.
    :ivar direction: DIRECTIONS affected by SITUATION.
    :ivar sections: Sections of ROUTE affected by SITUATION.
    :ivar stop_points: Stop Points of the ROUTE. Can be either all or
        only affected by SITUATION.
    :ivar route_links: ROUTE LINKs affected by SITUATION.
    :ivar extensions:
    """

    route_ref: RouteRefStructure | None = field(
        default=None,
        metadata={
            "name": "RouteRef",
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
    sections: AffectedRouteStructure.Sections | None = field(
        default=None,
        metadata={
            "name": "Sections",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_points: AffectedRouteStructure.StopPoints | None = field(
        default=None,
        metadata={
            "name": "StopPoints",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    route_links: AffectedRouteStructure.RouteLinks | None = field(
        default=None,
        metadata={
            "name": "RouteLinks",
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
    class Sections:
        """
        :ivar affected_section: Sections of ROUTE that is affected by
            SITUATION.
        """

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
        """
        :ivar affected_only: Indicates whether the list of STOP POINTS
            contains all STOP POINTS of ROUTE or only affected by
            SITUATION.
        :ivar affected_stop_point: Stop Point of the ROUTE
        :ivar link_projection_to_next_stop_point: GIs projection of Link
            to the next provided StopPoint. NB Line here means Geometry
            Polyline, not Transmodel Transport Line.
        """

        affected_only: bool | None = field(
            default=None,
            metadata={
                "name": "AffectedOnly",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "false",
            },
        )
        affected_stop_point: list[AffectedStopPointWithoutLineStructure] = (
            field(
                default_factory=list,
                metadata={
                    "name": "AffectedStopPoint",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                    "sequence": 1,
                },
            )
        )
        link_projection_to_next_stop_point: list[LinkProjectionStructure] = (
            field(
                default_factory=list,
                metadata={
                    "name": "LinkProjectionToNextStopPoint",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "sequence": 1,
                },
            )
        )

    @dataclass(kw_only=True)
    class RouteLinks:
        route_link_ref: list[RouteLinkRefStructure] = field(
            default_factory=list,
            metadata={
                "name": "RouteLinkRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
