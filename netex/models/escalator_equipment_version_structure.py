from __future__ import annotations

from dataclasses import dataclass, field

from .stair_equipment_version_structure import StairEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EscalatorEquipmentVersionStructure(StairEquipmentVersionStructure):
    """
    Type for an ESCALATOR EQUIPMENT.

    Attributes:
        tactile_actuators: Whether there are buttons to start the
            ESCALATOR if it is not moving, and whether these buttons are
            intended and suited for the visually impaired.
        energy_saving: Whether ESCALATOR is Energy Saving.
        dogs_must_be_carried: Whether dogs must be carried on ESCALATOR.
            +v1.1
        escalator_with_landing: Whether ESCALATOR has a landing. +v1.1
        monitoring_remote_control: Whether the escalator is equipped
            with a remote operation control system.
    """

    class Meta:
        name = "EscalatorEquipment_VersionStructure"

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
    dogs_must_be_carried: bool | None = field(
        default=None,
        metadata={
            "name": "DogsMustBeCarried",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    escalator_with_landing: bool | None = field(
        default=None,
        metadata={
            "name": "EscalatorWithLanding",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    monitoring_remote_control: bool | None = field(
        default=None,
        metadata={
            "name": "MonitoringRemoteControl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
