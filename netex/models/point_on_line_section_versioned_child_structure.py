from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .line_section_point_type_enumeration import (
    LineSectionPointTypeEnumeration,
)
from .point_on_section_versioned_child_structure import (
    PointOnSectionVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOnLineSectionVersionedChildStructure(
    PointOnSectionVersionedChildStructure
):
    """
    Type for a POINT on LINE SECTION.

    Attributes:
        line_section_point_type: Classification of POINT member.
        show_as_accessible: Whether POINT is to be shown as accessible.
        connecting_vehicle_modes: Connecting PT MODEs to show for POINT
            if different from POINT.
    """

    class Meta:
        name = "PointOnLineSection_VersionedChildStructure"

    line_section_point_type: LineSectionPointTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "LineSectionPointType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    show_as_accessible: bool | None = field(
        default=None,
        metadata={
            "name": "ShowAsAccessible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    connecting_vehicle_modes: Sequence[AllPublicTransportModesEnumeration] = (
        field(
            default_factory=list,
            metadata={
                "name": "ConnectingVehicleModes",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "tokens": True,
            },
        )
    )
