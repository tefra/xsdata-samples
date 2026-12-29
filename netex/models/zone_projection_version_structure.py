from __future__ import annotations

from dataclasses import dataclass, field

from .point_ref_structure import PointRefStructure
from .point_refs_rel_structure import PointRefsRelStructure
from .projection_version_structure import ProjectionVersionStructure
from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZoneProjectionVersionStructure(ProjectionVersionStructure):
    """
    Type for a ZONE PROJECTION.

    Attributes:
        projected_zone_ref: ZONE being projected.
        project_to_zone_ref: Reference to ZONE onto to which ZONE
            projects.
        project_to_point_ref: Reference to POINT to which centre of ZONE
            projects.
        points: Sequence of points making up PROJECTION.
    """

    class Meta:
        name = "ZoneProjection_VersionStructure"

    projected_zone_ref: ZoneRefStructure = field(
        metadata={
            "name": "ProjectedZoneRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    project_to_zone_ref: ZoneRefStructure | None = field(
        default=None,
        metadata={
            "name": "ProjectToZoneRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    project_to_point_ref: PointRefStructure | None = field(
        default=None,
        metadata={
            "name": "ProjectToPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    points: PointRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
