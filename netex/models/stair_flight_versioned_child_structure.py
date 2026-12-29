from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .entity_in_version_structure import VersionedChildStructure
from .handrail_enumeration import HandrailEnumeration
from .stair_end_structure import StairEndStructure
from .stair_ramp_enumeration import StairRampEnumeration
from .step_condition_enumeration import StepConditionEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StairFlightVersionedChildStructure(VersionedChildStructure):
    """
    Flight of stairs.

    Attributes:
        depth: Depth of Stairs.
        number_of_steps: Number of Steps on Stairs.
        step_height: Depth of an individual step, in metres rounded to
            the nearest cm.
        step_length: The length of the step, in metres rounded to the
            nearest cm.
        step_colour_contrast: Whether there is a colour contrast on step
            nosings.
        step_condition: Indicates the regularity of the steps.
        handrail_type: Type of handrail.
        handrail_height: Height of handrail from step.
        lower_handrail_height: Height of any additional lower handrail
            from step.
        tactile_writing: Indicates the presence of signage that can be
            read tactilely (in Braille for example) on the handrail.
        stair_ramp: Indicates the presence and type of a ramp included
            within the staircase.
        top_end: Properties of top of staircase.
        bottom_end: Properties of bottom of staircase.
        continuous_handrail: Whether Handrail is continuous from
            previous stage.
    """

    class Meta:
        name = "StairFlight_VersionedChildStructure"

    depth: Decimal | None = field(
        default=None,
        metadata={
            "name": "Depth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_steps: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfSteps",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    step_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "StepHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    step_length: Decimal | None = field(
        default=None,
        metadata={
            "name": "StepLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    step_colour_contrast: bool | None = field(
        default=None,
        metadata={
            "name": "StepColourContrast",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    step_condition: StepConditionEnumeration | None = field(
        default=None,
        metadata={
            "name": "StepCondition",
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
    stair_ramp: StairRampEnumeration | None = field(
        default=None,
        metadata={
            "name": "StairRamp",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "none",
        },
    )
    top_end: StairEndStructure | None = field(
        default=None,
        metadata={
            "name": "TopEnd",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    bottom_end: StairEndStructure | None = field(
        default=None,
        metadata={
            "name": "BottomEnd",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    continuous_handrail: bool | None = field(
        default=None,
        metadata={
            "name": "ContinuousHandrail",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
