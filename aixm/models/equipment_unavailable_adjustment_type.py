from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_equipment_unavailable_type import (
    CodeEquipmentUnavailableType,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.equipment_unavailable_adjustment_column_property_type import (
    EquipmentUnavailableAdjustmentColumnPropertyType,
)
from aixm.models.note_property_type import NotePropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class EquipmentUnavailableAdjustmentType(AbstractAixmobjectType):
    type_value: CodeEquipmentUnavailableType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    approach_lighting_inoperative: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "approachLightingInoperative",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    adjustment_inopcol: list[
        EquipmentUnavailableAdjustmentColumnPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "adjustmentINOPCol",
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
    extension: list[EquipmentUnavailableAdjustmentType.Extension] = field(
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
