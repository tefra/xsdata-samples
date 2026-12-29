from __future__ import annotations

from dataclasses import dataclass, field

from .boarding_position_ref import BoardingPositionRef
from .entity_in_version_structure import VersionedChildStructure
from .stop_place_entrance_ref import StopPlaceEntranceRef
from .vehicle_stopping_position_ref import VehicleStoppingPositionRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePositionAlignmentVersionStructure(VersionedChildStructure):
    """
    Type for a VEHICLE POSITION ALIGNMENT.

    Attributes:
        vehicle_stopping_position_ref:
        boarding_position_ref:
        stop_place_entrance_ref:
        order: Order of attribute -v2.0
    """

    class Meta:
        name = "VehiclePositionAlignment_VersionStructure"

    vehicle_stopping_position_ref: VehicleStoppingPositionRef | None = field(
        default=None,
        metadata={
            "name": "VehicleStoppingPositionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_position_ref: BoardingPositionRef | None = field(
        default=None,
        metadata={
            "name": "BoardingPositionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_place_entrance_ref: StopPlaceEntranceRef | None = field(
        default=None,
        metadata={
            "name": "StopPlaceEntranceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
