from __future__ import annotations

from dataclasses import dataclass, field

from .link_version_structure import LinkVersionStructure
from .mode_restriction_assessments_rel_structure import (
    ModeRestrictionAssessmentsRelStructure,
)
from .operational_context_ref import OperationalContextRef
from .route_point_ref_structure import RoutePointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RouteLinkVersionStructure(LinkVersionStructure):
    """
    Type for ROUTE LINK.

    Attributes:
        from_point_ref: Identifier of ROUTE POINT from which Link
            starts.
        to_point_ref: Identifier of ROUTE POINT at which Link ends.
        operational_context_ref:
        mode_restriction_assessments: Mode restriction assessments for
            ROUTE LINK +v1.2.2
    """

    class Meta:
        name = "RouteLink_VersionStructure"

    from_point_ref: RoutePointRefStructure = field(
        metadata={
            "name": "FromPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_point_ref: RoutePointRefStructure = field(
        metadata={
            "name": "ToPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    operational_context_ref: OperationalContextRef | None = field(
        default=None,
        metadata={
            "name": "OperationalContextRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mode_restriction_assessments: (
        ModeRestrictionAssessmentsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "modeRestrictionAssessments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
