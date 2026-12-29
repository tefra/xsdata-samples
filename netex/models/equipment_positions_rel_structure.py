from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .equipment_position import EquipmentPosition
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EquipmentPositionsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of EQUIPMENT POSITIONs.
    """

    class Meta:
        name = "equipmentPositions_RelStructure"

    equipment_position: Sequence[EquipmentPosition] = field(
        default_factory=list,
        metadata={
            "name": "EquipmentPosition",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
