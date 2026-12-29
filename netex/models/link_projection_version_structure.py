from __future__ import annotations

from dataclasses import dataclass, field

from .link_ref_structure import LinkRefStructure
from .point_on_link_by_value_structure import PointOnLinkByValueStructure
from .point_on_link_ref_structure import PointOnLinkRefStructure
from .projection_version_structure import ProjectionVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinkProjectionVersionStructure(ProjectionVersionStructure):
    """
    Type for a LINK PROJECTION.

    Attributes:
        projected_link_ref: Link that is being projected. Can be omitted
            if given by context.
        project_to_link_ref: Link onto which projected LINK is being
            projected.
        start_point_on_link_ref_or_start_point_on_link_by_value:
        end_point_on_link_ref_or_end_point_on_link_by_value:
    """

    class Meta:
        name = "LinkProjection_VersionStructure"

    projected_link_ref: LinkRefStructure | None = field(
        default=None,
        metadata={
            "name": "ProjectedLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    project_to_link_ref: LinkRefStructure | None = field(
        default=None,
        metadata={
            "name": "ProjectToLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_point_on_link_ref_or_start_point_on_link_by_value: (
        PointOnLinkRefStructure | PointOnLinkByValueStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "StartPointOnLinkRef",
                    "type": PointOnLinkRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "StartPointOnLinkByValue",
                    "type": PointOnLinkByValueStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    end_point_on_link_ref_or_end_point_on_link_by_value: (
        PointOnLinkRefStructure | PointOnLinkByValueStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "EndPointOnLinkRef",
                    "type": PointOnLinkRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "EndPointOnLinkByValue",
                    "type": PointOnLinkByValueStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
