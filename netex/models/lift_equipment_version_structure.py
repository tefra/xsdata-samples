from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .access_equipment_version_structure import AccessEquipmentVersionStructure
from .handrail_enumeration import HandrailEnumeration
from .reached_floor_announcement_enumeration import (
    ReachedFloorAnnouncementEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LiftEquipmentVersionStructure(AccessEquipmentVersionStructure):
    """
    Type for a LIFT EQUIPMENT.

    Attributes:
        depth: Depth of lift.
        maximum_load: Maximum load in Kilos.
        wheelchair_passable: Whether lift is judged wheelchair passable.
        wheelchair_turning_circle: Turning circle within Lift for a
            wheelchair.
        internal_width: Internal width of lift.
        internal_height: Internal height of lift.
        handrail_type: Type of handrail.
        handrail_height: Height of handrail from floor.
        lower_handrail_height: Height of lower handrail from floor.
        tactile_writing: Indicates the presence of signage that can be
            read tactilely (in Braille for example) on the handrail.
        call_button_height: Height of call button from ground (outside
            the cabin).
        direction_button_height: Height of direction call button from
            ground (outside the cabin).
        raised_buttons: Whether buttons are raised (inside and outside
            the cabin).
        braille_buttons: Whether buttons have braille (inside and
            outside the cabin).
        tactile_ground_floor_button: Indicates whether there is a
            tactile marker on the go to ground floor button (inside the
            cabin). +v1.1
        ground_mark_aligned_with_button: Indicates a tactile marker on
            the floor under, or aligned with, the buttons (outside the
            cabin). +v1.1
        through_loader: Whether lift is a through loader.
        mirror_on_opposite_side: Whether Lift has a mirror on opposite
            side.
        attendant: Whether Lift has an attendant.
        automatic: Whether lift is automatic.
        external_floor_selection: Whether the floor selection is made
            outside the lift.+v1.1
        alarm_button: Whether lift has alarm button.
        tactile_actuators: Whether all buttons have tactile markers
            suited for the visually impaired.
        audio_announcements: Whether Lift has AudioAnnouncements.
        accoustic_announcements: DEPRECATED - Spelling correction
            renamed to audio announcements. THIS value will be dropped
            at - so
        reached_floor_announcement: Whether the elevator car has a
            visual, tactile or audible display to announce the floor
            reached. This is different from AudioAnnouncements since
            AudioAnnouncements can be about different topics than
            reached floor (closing doors, up-down movement, etc.), and
            the ReachedFloorAnnouncement can be visual or tactile, and
            not only audio.
        magnetic_induction_loop: Indicates existence of a Magnetic
            Induction Loop. +v1.1
        signage_to_lift: Whether Lift has good signage to find it.
        suitable_for_cycles: Whether equipment is suitable for cycles.
        buttons_height: Indicates buttons height (in metres, uppermost
            button inside the cabin).
    """

    class Meta:
        name = "LiftEquipment_VersionStructure"

    depth: Decimal | None = field(
        default=None,
        metadata={
            "name": "Depth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_load: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumLoad",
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
    wheelchair_turning_circle: Decimal | None = field(
        default=None,
        metadata={
            "name": "WheelchairTurningCircle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    internal_width: Decimal | None = field(
        default=None,
        metadata={
            "name": "InternalWidth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    internal_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "InternalHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    handrail_type: HandrailEnumeration | None = field(
        default=None,
        metadata={
            "name": "HandrailType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    handrail_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "HandrailHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    lower_handrail_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "LowerHandrailHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tactile_writing: bool | None = field(
        default=None,
        metadata={
            "name": "TactileWriting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    call_button_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "CallButtonHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    direction_button_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "DirectionButtonHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    raised_buttons: bool | None = field(
        default=None,
        metadata={
            "name": "RaisedButtons",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    braille_buttons: bool | None = field(
        default=None,
        metadata={
            "name": "BrailleButtons",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tactile_ground_floor_button: bool | None = field(
        default=None,
        metadata={
            "name": "TactileGroundFloorButton",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ground_mark_aligned_with_button: bool | None = field(
        default=None,
        metadata={
            "name": "GroundMarkAlignedWithButton",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    through_loader: bool | None = field(
        default=None,
        metadata={
            "name": "ThroughLoader",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mirror_on_opposite_side: bool | None = field(
        default=None,
        metadata={
            "name": "MirrorOnOppositeSide",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    attendant: bool | None = field(
        default=None,
        metadata={
            "name": "Attendant",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    automatic: bool | None = field(
        default=None,
        metadata={
            "name": "Automatic",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    external_floor_selection: bool | None = field(
        default=None,
        metadata={
            "name": "ExternalFloorSelection",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    alarm_button: bool | None = field(
        default=None,
        metadata={
            "name": "AlarmButton",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tactile_actuators: bool | None = field(
        default=None,
        metadata={
            "name": "TactileActuators",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    audio_announcements: bool | None = field(
        default=None,
        metadata={
            "name": "AudioAnnouncements",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accoustic_announcements: bool | None = field(
        default=None,
        metadata={
            "name": "AccousticAnnouncements",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    reached_floor_announcement: ReachedFloorAnnouncementEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "ReachedFloorAnnouncement",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "empty_value": "visual",
            },
        )
    )
    magnetic_induction_loop: bool | None = field(
        default=None,
        metadata={
            "name": "MagneticInductionLoop",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    signage_to_lift: bool | None = field(
        default=None,
        metadata={
            "name": "SignageToLift",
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
    buttons_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "ButtonsHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
