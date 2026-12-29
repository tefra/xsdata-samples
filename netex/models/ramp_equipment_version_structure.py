from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .access_equipment_version_structure import AccessEquipmentVersionStructure
from .gradient_enumeration import GradientEnumeration
from .handrail_enumeration import HandrailEnumeration
from .ramp_turning_space_position_enumeration import (
    RampTurningSpacePositionEnumeration,
)
from .safety_edge_enumeration import SafetyEdgeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RampEquipmentVersionStructure(AccessEquipmentVersionStructure):
    """
    Type for a RAMP EQUIPMENT.

    Attributes:
        length: Length of ramp in metres. In the case of a mobile ramp
            associated with a vehicle this element is used to convey the
            length the ramp needs to be extended from the vehicle. This
            indicates the minimally necessary width of the Quay.
        maximum_load: Maximum load in kilograms. Mainly used for mobile
            ramps.
        gradient: Gradient of ramp in degrees.
        gradient_type: Gradient of ramp fixed values.+v1.1
        pedestal: Whether ramp is on a pedestal.
        handrail_type: Type of handrail.
        handrail_height: Height of handrail.
        lower_handrail_height: Height of any additional lower handrail.
        tactile_writing: Indicates the presence of signage that can be
            read tactilely (in Braille for example) on the handrail.
        tactile_guidance_strips: Whether ramp has tactile guidance
            strips.
        visual_guidance_bands: Whether ramp has visual guidance bands or
            guidance strips.
        temporary: Whether ramp is temporary or permanent.
        suitable_for_cycles: Whether equipment is suitable for cycles.
        rest_stop_distance: The maximum distance between two resting
            levels, in metres rounded to the nearest cm. It is
            recommended to install a rest platform at the bottom and top
            of each ramp, as well as every 10 metres in the case of a
            long ramp.
        safety_edge: Whether there is a wheel guard (side border
            intended to block the wheel of the wheelchair to prevent
            falls).
        turning_space: Position of the manoeuvring space (for
            wheelchairs).
    """

    class Meta:
        name = "RampEquipment_VersionStructure"

    length: Decimal | None = field(
        default=None,
        metadata={
            "name": "Length",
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
    gradient: int | None = field(
        default=None,
        metadata={
            "name": "Gradient",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gradient_type: GradientEnumeration | None = field(
        default=None,
        metadata={
            "name": "GradientType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    pedestal: bool | None = field(
        default=None,
        metadata={
            "name": "Pedestal",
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
    tactile_guidance_strips: bool | None = field(
        default=None,
        metadata={
            "name": "TactileGuidanceStrips",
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
        },
    )
    temporary: bool | None = field(
        default=None,
        metadata={
            "name": "Temporary",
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
    rest_stop_distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "RestStopDistance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    safety_edge: SafetyEdgeEnumeration | None = field(
        default=None,
        metadata={
            "name": "SafetyEdge",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    turning_space: RampTurningSpacePositionEnumeration | None = field(
        default=None,
        metadata={
            "name": "TurningSpace",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
