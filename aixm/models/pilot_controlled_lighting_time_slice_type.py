from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_intensity_stand_by_type import CodeIntensityStandByType
from aixm.models.code_pilot_controlled_lighting_type import (
    CodePilotControlledLightingType,
)
from aixm.models.ground_light_system_property_type import (
    GroundLightSystemPropertyType,
)
from aixm.models.light_activation_property_type import (
    LightActivationPropertyType,
)
from aixm.models.no_number_type import NoNumberType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.text_instruction_type import TextInstructionType
from aixm.models.val_duration_type import ValDurationType
from aixm.models.val_frequency_type import ValFrequencyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PilotControlledLightingTimeSliceType(AbstractAixmtimeSliceType):
    type_value: CodePilotControlledLightingType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    duration: ValDurationType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    intensity_steps: NoNumberType | None = field(
        default=None,
        metadata={
            "name": "intensitySteps",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    stand_by_intensity: CodeIntensityStandByType | None = field(
        default=None,
        metadata={
            "name": "standByIntensity",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    radio_frequency: ValFrequencyType | None = field(
        default=None,
        metadata={
            "name": "radioFrequency",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    activation_instruction: TextInstructionType | None = field(
        default=None,
        metadata={
            "name": "activationInstruction",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    controlled_light_intensity: list[LightActivationPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "controlledLightIntensity",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    activated_ground_lighting: list[GroundLightSystemPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "activatedGroundLighting",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[PilotControlledLightingTimeSliceType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
