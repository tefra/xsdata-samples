from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .boarding_positions_rel_structure import BoardingPositionsRelStructure
from .compass_bearing8_enumeration import CompassBearing8Enumeration
from .destination_display_views_rel_structure import (
    DestinationDisplayViewsRelStructure,
)
from .public_code_structure import PublicCodeStructure
from .quay_ref_structure import QuayRefStructure
from .quay_type_enumeration import QuayTypeEnumeration
from .stop_place_space_version_structure import StopPlaceSpaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class QuayVersionStructure(StopPlaceSpaceVersionStructure):
    """
    Type for QUAY.

    Attributes:
        public_code: Pubic identifier code of QUAY.
        plate_code: Plate number for QUAY. An arbitrary asset number
            that may be placed on stop to identify it.
        short_code: A 20 bit number used for wireless cleardown of stop
            displays by some AVL systems.
        destinations: Default Destination headings for QUAY.
        compass_bearing: Heading of QUAY relative to street.
        compass_octant: Heading of QUAY relative to street in Octants.
        quay_type: Type of QUAY.
        platform_height: Height of the platform relative to the ground
            (bus) or the rail track.
        edge_to_track_center_distance: Distance between the track centre
            and the platform edge parallel to the running plane (bq), as
            defined in chapter 13 of EN 15273-3:2013.
        parent_quay_ref: if QUAY is a subzone of another QUAY,
            identifies parent.
        boarding_positions: BOARDING POSITIONs within QUAY.
    """

    class Meta:
        name = "Quay_VersionStructure"

    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    plate_code: str | None = field(
        default=None,
        metadata={
            "name": "PlateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_code: int | None = field(
        default=None,
        metadata={
            "name": "ShortCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    destinations: DestinationDisplayViewsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    compass_bearing: float | None = field(
        default=None,
        metadata={
            "name": "CompassBearing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    compass_octant: CompassBearing8Enumeration | None = field(
        default=None,
        metadata={
            "name": "CompassOctant",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    quay_type: QuayTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "QuayType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    platform_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "PlatformHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    edge_to_track_center_distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "EdgeToTrackCenterDistance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parent_quay_ref: QuayRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentQuayRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_positions: BoardingPositionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "boardingPositions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
