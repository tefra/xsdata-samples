from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .link_ref_structure import LinkRefStructure
from .network_restriction_version_structure import (
    NetworkRestrictionVersionStructure,
)
from .point_ref_structure import PointRefStructure
from .transport_type_ref_structure import TransportTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OvertakingPossibilityVersionStructure(
    NetworkRestrictionVersionStructure
):
    """
    Type for an OVERTAKING POSSIBILITY.

    Attributes:
        overtaking_width: Width at overtaking point.
        overtaking_on_link_ref: Identifier of an INFRASTRUCTURE LINK
            over which two vehicles of the specified VEHICLE TYPE may
            pass in the directions of the link.
        overtaking_at_point_ref: Identifier of a point at which two
            vehicles of the specified VEHICLE TYPE may overtake or not
            overtake.
        overtaking_vehicle_type_ref: TYPE OF VEHICLE that may overtake.
        overtaken_vehicle_type_ref: TYPE OF VEHICLE that may be
            overtaken.
    """

    class Meta:
        name = "OvertakingPossibility_VersionStructure"

    overtaking_width: Decimal | None = field(
        default=None,
        metadata={
            "name": "OvertakingWidth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    overtaking_on_link_ref: LinkRefStructure = field(
        metadata={
            "name": "OvertakingOnLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    overtaking_at_point_ref: PointRefStructure | None = field(
        default=None,
        metadata={
            "name": "OvertakingAtPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    overtaking_vehicle_type_ref: TransportTypeRefStructure | None = field(
        default=None,
        metadata={
            "name": "OvertakingVehicleTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    overtaken_vehicle_type_ref: TransportTypeRefStructure | None = field(
        default=None,
        metadata={
            "name": "OvertakenVehicleTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
