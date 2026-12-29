from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_version_structure import AccessEquipmentVersionStructure
from .bollard_crossing_enumeration import BollardCrossingEnumeration
from .crossing_type_enumeration import CrossingTypeEnumeration
from .marking_status_enumeration import MarkingStatusEnumeration
from .tactile_warning_strip_enumeration import TactileWarningStripEnumeration
from .visual_obstacle_enumeration import VisualObstacleEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CrossingEquipmentVersionStructure(AccessEquipmentVersionStructure):
    """
    Type for a CROSSING EQUIPMENT.

    Attributes:
        crossing_type: Type of CROSSING.
        zebra_crossing: Whether CROSSING is marked as Zebra.
        pedestrian_lights: Whether there are lights for pedestrians to
            cross by.
        acoustic_device_sensors: Whether crossing has Acoustic Device
            sensors.
        acoustic_crossing_aids: Whether crossing has Acoustic Crossing
            aids.
        tactile_guidance_strips: Whether crossing has tactile guidance
            strips.
        tactile_warning_strip: Whether crossing has tactile warning
            strip. +v1.1
        visual_guidance_bands: Whether crossing has visual guidance
            bands or guidance strips.
        dropped_kerb: Whether crossing has dropped Kerb.
        suitable_for_cycles: Whether equipment is suitable for cycles.
        marking_status: Status of the ground marking of the crossing.
        vibrating_crossing_aids: Indicates the presence of a device
            delivering vibrations to facilitate the crossing of visually
            impaired people.
        bump_crossing: Indicates whether the pedestrian crossing is
            convex, curved (it goes up then down).
        visual_obstacle: Indicates the presence and type of visual
            obstacle to visibility. The visual obstacle is an element,
            positioned up to 5 metres upstream of the crossing, and
            which hinders the pedestrian from seeing and being seen when
            crossing.
        bollard_crossing: Indicates the presence of bollards intended to
            protect pedestrians.
    """

    class Meta:
        name = "CrossingEquipment_VersionStructure"

    crossing_type: CrossingTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "CrossingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    zebra_crossing: bool | None = field(
        default=None,
        metadata={
            "name": "ZebraCrossing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    pedestrian_lights: bool | None = field(
        default=None,
        metadata={
            "name": "PedestrianLights",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    acoustic_device_sensors: bool | None = field(
        default=None,
        metadata={
            "name": "AcousticDeviceSensors",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    acoustic_crossing_aids: bool | None = field(
        default=None,
        metadata={
            "name": "AcousticCrossingAids",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    tactile_guidance_strips: bool | None = field(
        default=None,
        metadata={
            "name": "TactileGuidanceStrips",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    tactile_warning_strip: TactileWarningStripEnumeration | None = field(
        default=None,
        metadata={
            "name": "TactileWarningStrip",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    visual_guidance_bands: bool | None = field(
        default=None,
        metadata={
            "name": "VisualGuidanceBands",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    dropped_kerb: bool | None = field(
        default=None,
        metadata={
            "name": "DroppedKerb",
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
    marking_status: MarkingStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "MarkingStatus",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "good",
        },
    )
    vibrating_crossing_aids: bool | None = field(
        default=None,
        metadata={
            "name": "VibratingCrossingAids",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    bump_crossing: bool | None = field(
        default=None,
        metadata={
            "name": "BumpCrossing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    visual_obstacle: VisualObstacleEnumeration | None = field(
        default=None,
        metadata={
            "name": "VisualObstacle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    bollard_crossing: BollardCrossingEnumeration | None = field(
        default=None,
        metadata={
            "name": "BollardCrossing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
