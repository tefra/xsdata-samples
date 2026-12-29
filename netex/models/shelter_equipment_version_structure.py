from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .waiting_equipment_version_structure import (
    WaitingEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ShelterEquipmentVersionStructure(WaitingEquipmentVersionStructure):
    """
    Type for a SHELTER EQUIPMENT.

    Attributes:
        enclosed: Whether shelter is enclosed.
        distance_from_nearest_kerb: Distance from Kerb / boarding point.
    """

    class Meta:
        name = "ShelterEquipment_VersionStructure"

    enclosed: bool | None = field(
        default=None,
        metadata={
            "name": "Enclosed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    distance_from_nearest_kerb: Decimal | None = field(
        default=None,
        metadata={
            "name": "DistanceFromNearestKerb",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
