from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_meteo_conditions_type import CodeMeteoConditionsType
from aixm.models.code_value_interpretation_type import (
    CodeValueInterpretationType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_type import ValDistanceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MeteorologyType(AbstractAixmobjectType):
    flight_conditions: CodeMeteoConditionsType | None = field(
        default=None,
        metadata={
            "name": "flightConditions",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    visibility: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    visibility_interpretation: CodeValueInterpretationType | None = field(
        default=None,
        metadata={
            "name": "visibilityInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    runway_visual_range: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "runwayVisualRange",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    runway_visual_range_interpretation: CodeValueInterpretationType | None = (
        field(
            default=None,
            metadata={
                "name": "runwayVisualRangeInterpretation",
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
    extension: list[MeteorologyType.Extension] = field(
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
