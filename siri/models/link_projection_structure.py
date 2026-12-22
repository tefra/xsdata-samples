from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_projection import AbstractProjection
from siri.models.point_projection import PointProjection

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class LinkProjectionStructure(AbstractProjection):
    """
    Type for PROJECTION as a geospatial polyline.

    :ivar line: Ordered sequence of points. There must always be a start
        and end point.
    """

    line: LinkProjectionStructure.Line | None = field(
        default=None,
        metadata={
            "name": "Line",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )

    @dataclass(kw_only=True)
    class Line:
        point_projection: list[PointProjection] = field(
            default_factory=list,
            metadata={
                "name": "PointProjection",
                "type": "Element",
                "namespace": "http://www.ifopt.org.uk/ifopt",
                "min_occurs": 2,
            },
        )
