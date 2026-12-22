from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_projection import AbstractProjection
from siri.models.point_projection import PointProjection

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class ZoneProjectionStructure(AbstractProjection):
    """
    Type for PROJECTION as a geospatial zone.

    :ivar boundary: Boundary line of Zone as an ordered set of points.
    """

    boundary: list[ZoneProjectionStructure.Boundary] = field(
        default_factory=list,
        metadata={
            "name": "Boundary",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class Boundary:
        point_projection: list[PointProjection] = field(
            default_factory=list,
            metadata={
                "name": "PointProjection",
                "type": "Element",
                "namespace": "http://www.ifopt.org.uk/ifopt",
                "min_occurs": 3,
            },
        )
