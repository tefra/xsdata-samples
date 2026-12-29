from __future__ import annotations

from dataclasses import dataclass

from .sensor_equipment_ref_structure import SensorEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorEquipmentRef(SensorEquipmentRefStructure):
    """
    Identifier of a SENSOR EQUIPMENT. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
