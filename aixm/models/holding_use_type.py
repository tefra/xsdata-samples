from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_holding_use_type import CodeHoldingUseType
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.holding_pattern_property_type import (
    HoldingPatternPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.text_instruction_type import TextInstructionType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingUseType(AbstractAixmobjectType):
    holding_use: CodeHoldingUseType | None = field(
        default=None,
        metadata={
            "name": "holdingUse",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    instruction: TextInstructionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    instructed_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "instructedAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    instruction_altitude_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "instructionAltitudeReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    the_holding_pattern: HoldingPatternPropertyType | None = field(
        default=None,
        metadata={
            "name": "theHoldingPattern",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
    extension: list[HoldingUseType.Extension] = field(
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
