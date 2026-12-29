from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_beacon_equipment_version_structure import (
    PassengerBeaconEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBeaconEquipment(PassengerBeaconEquipmentVersionStructure):
    """
    Specialisation of PASSENGER EQUIPMENT for beacons.

    For SSID or UUID always use PublicCode. Be aware that when using
    VEHICLE TYPE or VEHICLE PROFILE only the type of the beacon can be
    described. The information about the relevant real beacon often can
    only be provided when the actual VEHICLE is known.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
