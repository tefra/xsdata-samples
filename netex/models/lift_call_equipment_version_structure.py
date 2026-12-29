from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .access_equipment_version_structure import AccessEquipmentVersionStructure
from .compass_bearing8_enumeration import CompassBearing8Enumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LiftCallEquipmentVersionStructure(AccessEquipmentVersionStructure):
    """
    Attributes:
        call_button_height: Height of call button from ground.
        raised_buttons: Whether buttons are raised.
        braille_buttons: Whether buttons have braille.
        ground_mark_aligned_with_button: Indicates a tactile marker on
            floor under the buttons (or aligned with). +v1.1
        audio_announcements: Whether LIFT has AudioAnnouncements.
        magnetic_induction_loop: Indicates existence of a magnetic
            induction loop. +v1.1
        door_orientation: The direction from which to approach the
            door(s).
        monitoring_remote_control: Whether the lift is equipped with a
            remote operation control system.
    """

    class Meta:
        name = "LiftCallEquipment_VersionStructure"

    call_button_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "CallButtonHeight",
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
    ground_mark_aligned_with_button: bool | None = field(
        default=None,
        metadata={
            "name": "GroundMarkAlignedWithButton",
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
    magnetic_induction_loop: bool | None = field(
        default=None,
        metadata={
            "name": "MagneticInductionLoop",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    door_orientation: Sequence[CompassBearing8Enumeration] = field(
        default_factory=list,
        metadata={
            "name": "DoorOrientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "max_occurs": 2,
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
