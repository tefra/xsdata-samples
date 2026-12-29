from __future__ import annotations

from dataclasses import dataclass

from .passenger_beacon_equipment_ref_structure import (
    PassengerBeaconEquipmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBeaconEquipmentRef(PassengerBeaconEquipmentRefStructure):
    """
    Reference of an BEACON EQUIPMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
