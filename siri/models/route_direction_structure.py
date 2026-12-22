from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.direction_structure import DirectionStructure
from siri.models.extensions_1 import Extensions1
from siri.models.journey_pattern_ref import JourneyPatternRef
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.stop_point_in_pattern_structure import (
    StopPointInPatternStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RouteDirectionStructure(DirectionStructure):
    """
    Summary information about a Direction of a Line.

    :ivar journey_patterns: JourneyPatterns in Direction of route (since
        SIRI 2.0)
    :ivar extensions:
    """

    journey_patterns: RouteDirectionStructure.JourneyPatterns | None = field(
        default=None,
        metadata={
            "name": "JourneyPatterns",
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
    class JourneyPatterns:
        """
        :ivar journey_pattern: JourneyPattern. (since SIRI 2.0)
        """

        journey_pattern: list[
            RouteDirectionStructure.JourneyPatterns.JourneyPattern
        ] = field(
            default_factory=list,
            metadata={
                "name": "JourneyPattern",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

        @dataclass(kw_only=True)
        class JourneyPattern:
            """
            :ivar journey_pattern_ref:
            :ivar name: Name Of Journey Pattern (SIRI 2.0)
            :ivar stops_in_pattern: Ordered collection of STOP POINTs
                the LINE and direction. Detail level is 'stops'. (since
                SIRI 2.0)
            """

            journey_pattern_ref: JourneyPatternRef | None = field(
                default=None,
                metadata={
                    "name": "JourneyPatternRef",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            name: list[NaturalLanguageStringStructure] = field(
                default_factory=list,
                metadata={
                    "name": "Name",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            stops_in_pattern: (
                RouteDirectionStructure.JourneyPatterns.JourneyPattern.StopsInPattern
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "StopsInPattern",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )

            @dataclass(kw_only=True)
            class StopsInPattern:
                """
                :ivar stop_point_in_pattern: Stop within Route of LINE.
                    Detail level is 'stop' (since SIRI 2.0)
                """

                stop_point_in_pattern: list[StopPointInPatternStructure] = (
                    field(
                        default_factory=list,
                        metadata={
                            "name": "StopPointInPattern",
                            "type": "Element",
                            "namespace": "http://www.siri.org.uk/siri",
                            "min_occurs": 2,
                        },
                    )
                )
