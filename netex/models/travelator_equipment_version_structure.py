from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .access_equipment_version_structure import AccessEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelatorEquipmentVersionStructure(AccessEquipmentVersionStructure):
    """
    Type for a TRAVELATOR EQUIPMENT.

    Attributes:
        tactile_actuators: Whether there are buttons to start the
            TRAVELATOR if it is not moving, and whether these buttons
            are intended and suited for the visually impaired.
        energy_saving: Whether Travelator is Energy Saving.
        speed: Speed of travelator.
        length: Length (integer in meters).+v1.1
        gradient: Maximum gradient in degrees for inclined moving
            walks.+v1.1
        integrates_an_escalator_part: Whether the moving walk has an
            escalator part. +v1.1
    """

    class Meta:
        name = "TravelatorEquipment_VersionStructure"

    tactile_actuators: bool | None = field(
        default=None,
        metadata={
            "name": "TactileActuators",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    energy_saving: bool | None = field(
        default=None,
        metadata={
            "name": "EnergySaving",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    speed: Decimal | None = field(
        default=None,
        metadata={
            "name": "Speed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    length: Decimal | None = field(
        default=None,
        metadata={
            "name": "Length",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gradient: Decimal | None = field(
        default=None,
        metadata={
            "name": "Gradient",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    integrates_an_escalator_part: bool | None = field(
        default=None,
        metadata={
            "name": "IntegratesAnEscalatorPart",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
