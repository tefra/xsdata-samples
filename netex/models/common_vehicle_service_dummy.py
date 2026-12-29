from __future__ import annotations

from dataclasses import dataclass

from .equipment_version_structure import EquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommonVehicleServiceDummy(EquipmentVersionStructure):
    """
    Dummy type to work around SG limitation.
    """

    class Meta:
        name = "CommonVehicleService_Dummy"
        namespace = "http://www.netex.org.uk/netex"
