from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.annotated_stop_point_structure import (
    AnnotatedStopPointStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.line_shape_structure import LineShapeStructure
from siri.models.link_projection_structure import LinkProjectionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopPointInPatternStructure(AnnotatedStopPointStructure):
    """
    Summary information about a stop within line.

    :ivar order: Order of STOP POINT in route (since SIRI 2.0)
    :ivar onward_link_shape: Plot of points from this stop to next Stop.
        Detail level is 'full'. (since SIRI 2.0)
    :ivar link_projection_to_next_stop_point: GIs projection of Link to
        the next provided StopPoint. NB Line here means Geometry
        Polyline, not Transmodel Transport Line.
    :ivar extensions:
    """

    order: int = field(
        metadata={
            "name": "Order",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    onward_link_shape: LineShapeStructure | None = field(
        default=None,
        metadata={
            "name": "OnwardLinkShape",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    link_projection_to_next_stop_point: LinkProjectionStructure | None = field(
        default=None,
        metadata={
            "name": "LinkProjectionToNextStopPoint",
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
