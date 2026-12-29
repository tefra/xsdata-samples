from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .boarding_position_type_enumeration import BoardingPositionTypeEnumeration
from .entrance_refs_rel_structure import EntranceRefsRelStructure
from .public_code_structure import PublicCodeStructure
from .stop_place_space_version_structure import StopPlaceSpaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BoardingPositionVersionStructure(StopPlaceSpaceVersionStructure):
    """
    Type for a BOARDING POSITION.

    Attributes:
        public_code: Pubic identifier code of BOARDING POSITION.
        boarding_position_type: Classifier of BOARDING POSITION.
        boarding_position_entrances: Entrances to BOARDING POSITION.
        platform_height: Height of the platform relative to the ground
            (bus) or the rail track.
        edge_to_track_center_distance: Distance between the track centre
            and the platform edge parallel to the running plane (bq), as
            defined in chapter 13 of EN 15273-3:2013.
    """

    class Meta:
        name = "BoardingPosition_VersionStructure"

    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_position_type: BoardingPositionTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "BoardingPositionType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_position_entrances: EntranceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "boardingPositionEntrances",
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
