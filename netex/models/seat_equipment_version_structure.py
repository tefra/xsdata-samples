from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .spot_equipment_version_structure import SpotEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeatEquipmentVersionStructure(SpotEquipmentVersionStructure):
    class Meta:
        name = "SeatEquipment_VersionStructure"

    seat_back_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "SeatBackHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    seat_depth: Decimal | None = field(
        default=None,
        metadata={
            "name": "SeatDepth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_foldup: bool | None = field(
        default=None,
        metadata={
            "name": "IsFoldup",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_reclining: bool | None = field(
        default=None,
        metadata={
            "name": "IsReclining",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    maximum_recline: int | None = field(
        default=None,
        metadata={
            "name": "MaximumRecline",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_reversible: bool | None = field(
        default=None,
        metadata={
            "name": "IsReversible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    can_rotate: bool | None = field(
        default=None,
        metadata={
            "name": "canRotate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
