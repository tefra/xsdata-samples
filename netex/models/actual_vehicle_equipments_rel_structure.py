from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .actual_vehicle_equipment import ActualVehicleEquipment
from .containment_aggregation_structure import ContainmentAggregationStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActualVehicleEquipmentsRelStructure(ContainmentAggregationStructure):
    """
    List of ACTUAL VEHICLE EQUIPMENT.
    """

    class Meta:
        name = "actualVehicleEquipments_RelStructure"

    actual_vehicle_equipment: Sequence[ActualVehicleEquipment] = field(
        default_factory=list,
        metadata={
            "name": "ActualVehicleEquipment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
