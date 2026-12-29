from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .access_equipment_version_structure import AccessEquipmentVersionStructure
from .compass_bearing8_enumeration import CompassBearing8Enumeration
from .door_handle_enumeration import DoorHandleEnumeration
from .door_type_enumeration import DoorTypeEnumeration
from .entrance_attention_enumeration import EntranceAttentionEnumeration
from .entrance_turning_space_position_enumeration import (
    EntranceTurningSpacePositionEnumeration,
)
from .necessary_force_enumeration import NecessaryForceEnumeration
from .staffing_enumeration import StaffingEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntranceEquipmentVersionStructure(AccessEquipmentVersionStructure):
    """
    Type for an ENTRANCE EQUIPMENT.

    Attributes:
        door: Whether there is a door in the entrance. If false, opening
            does not have door.
        door_orientation: Pointing towards outside (or, for doors within
            a StopPlace, to label the side as outside). +v1.3.1
        door_handle_outside: Type of door handle. +v1.3.1
        door_handle_inside:
        kept_open: Whether the door is kept open. +v1.3.1
        revolving_door: Whether door is revolving. Only applies if door
            is specified.
        door_type: Type of door; hinged, sliding, etc. +v2.0
        barrier: Whether there is a physical barrier across the doorway.
        number_of_gates: Number of gates in barrier or entrance.
        staffing: Staffing of entrance or barrier.
        entrance_requires_staffing: Whether entrance requires staff for
            use.
        entrance_requires_ticket: Whether passage requires ticket.
        entrance_requires_passport: Whether passage requires passport.
        drop_kerb_outside: Whether there is a drop Kerb outside door.
        acoustic_sensor: Whether door has acoustic sensors.
        automatic_door: Whether doors are automatic.
        door_control_element_height: Indicates door control element
            height. This could be e.g. a door handle or a door button.
        glass_door: Whether door is made of glass.
        airlock: Whether there is an airlock. +v1.1
        wheelchair_passable: Door can be passed in a wheel chair.
        wheelchair_unaided: Can be passed in a wheel chair unaided.
        audio_or_video_intercom: Whether there is an audio or video
            communication needed for access. +v1.1
        entrance_attention: Nature of doorbell help point etc needed to
            operate door.
        doorstep_mark: Whether there is a tactile doorstep mark. +v1.1
        necessary_force_to_open: Necessary force to open the door. +v1.1
        suitable_for_cycles: Whether equipment is suitable for cycles.
        audio_passthrough_indicator: Whether there is an audio signal
            indicating passing through.
        ramp_doorbell: When there is a removable ramp, whether the
            entrance has a dedicated doorbell to ask for the ramp.
        recognizable: Whether the entrance is easily identifiable in its
            environment taking into account architecture, signage and
            visual contrast.
        turning_space_position: Position of the turning space: the
            manoeuvring space for wheelchairs is a space left in the
            immediate vicinity of the door to operate it correctly and
            is (should be) materialised by a rectangle located at the
            base of the door.
        wheelchair_turning_circle: Turning circle within the turning
            space for a wheelchair.
    """

    class Meta:
        name = "EntranceEquipment_VersionStructure"

    door: bool | None = field(
        default=None,
        metadata={
            "name": "Door",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    door_orientation: CompassBearing8Enumeration | None = field(
        default=None,
        metadata={
            "name": "DoorOrientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    door_handle_outside: DoorHandleEnumeration | None = field(
        default=None,
        metadata={
            "name": "DoorHandleOutside",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    door_handle_inside: DoorHandleEnumeration | None = field(
        default=None,
        metadata={
            "name": "DoorHandleInside",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    kept_open: bool | None = field(
        default=None,
        metadata={
            "name": "KeptOpen",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    revolving_door: bool | None = field(
        default=None,
        metadata={
            "name": "RevolvingDoor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    door_type: DoorTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "DoorType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    barrier: bool | None = field(
        default=None,
        metadata={
            "name": "Barrier",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_gates: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfGates",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    staffing: StaffingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Staffing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entrance_requires_staffing: bool | None = field(
        default=None,
        metadata={
            "name": "EntranceRequiresStaffing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entrance_requires_ticket: bool | None = field(
        default=None,
        metadata={
            "name": "EntranceRequiresTicket",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entrance_requires_passport: bool | None = field(
        default=None,
        metadata={
            "name": "EntranceRequiresPassport",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    drop_kerb_outside: bool | None = field(
        default=None,
        metadata={
            "name": "DropKerbOutside",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    acoustic_sensor: bool | None = field(
        default=None,
        metadata={
            "name": "AcousticSensor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    automatic_door: bool | None = field(
        default=None,
        metadata={
            "name": "AutomaticDoor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    door_control_element_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "DoorControlElementHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    glass_door: bool | None = field(
        default=None,
        metadata={
            "name": "GlassDoor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    airlock: bool | None = field(
        default=None,
        metadata={
            "name": "Airlock",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_passable: bool | None = field(
        default=None,
        metadata={
            "name": "WheelchairPassable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_unaided: bool | None = field(
        default=None,
        metadata={
            "name": "WheelchairUnaided",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    audio_or_video_intercom: bool | None = field(
        default=None,
        metadata={
            "name": "AudioOrVideoIntercom",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entrance_attention: EntranceAttentionEnumeration | None = field(
        default=None,
        metadata={
            "name": "EntranceAttention",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    doorstep_mark: bool | None = field(
        default=None,
        metadata={
            "name": "DoorstepMark",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    necessary_force_to_open: NecessaryForceEnumeration | None = field(
        default=None,
        metadata={
            "name": "NecessaryForceToOpen",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    suitable_for_cycles: bool | None = field(
        default=None,
        metadata={
            "name": "SuitableForCycles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    audio_passthrough_indicator: bool | None = field(
        default=None,
        metadata={
            "name": "AudioPassthroughIndicator",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ramp_doorbell: bool | None = field(
        default=None,
        metadata={
            "name": "RampDoorbell",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    recognizable: bool | None = field(
        default=None,
        metadata={
            "name": "Recognizable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    turning_space_position: EntranceTurningSpacePositionEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "TurningSpacePosition",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    wheelchair_turning_circle: Decimal | None = field(
        default=None,
        metadata={
            "name": "WheelchairTurningCircle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
