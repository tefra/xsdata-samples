from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.destination import Destination
from siri.models.extensions_1 import Extensions1
from siri.models.line_ref_structure import LineRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.route_direction_structure import RouteDirectionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AnnotatedLineStructure:
    """
    Summary information about a LINE type.

    :ivar line_ref: Identifier of LINE.
    :ivar line_name: Name of LINE. (Unbounded since SIRI 2.0)
    :ivar monitored: Whether the LINE has real-time info. Default is
        'true'.
    :ivar destinations: DESTINATIONs to which the LINE runs. Detail
        level is 'normal'
    :ivar directions: DIRECTIONs and Stops for the LINE. 'normal'
    :ivar extensions:
    """

    line_ref: LineRefStructure = field(
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    line_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "LineName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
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
    destinations: AnnotatedLineStructure.Destinations | None = field(
        default=None,
        metadata={
            "name": "Destinations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    directions: AnnotatedLineStructure.Directions | None = field(
        default=None,
        metadata={
            "name": "Directions",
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
    class Destinations:
        destination: list[Destination] = field(
            default_factory=list,
            metadata={
                "name": "Destination",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class Directions:
        """
        :ivar direction: Directions of Route
        """

        direction: list[RouteDirectionStructure] = field(
            default_factory=list,
            metadata={
                "name": "Direction",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
