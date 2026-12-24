from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_approach_type import CodeApproachType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class EquipmentUnavailableAdjustmentColumnType(AbstractAixmobjectType):
    guidance_equipment: CodeApproachType | None = field(
        default=None,
        metadata={
            "name": "guidanceEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    landing_system_lights: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "landingSystemLights",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    equipment_rvr: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "equipmentRVR",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    visibility_adjustment: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "visibilityAdjustment",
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
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[EquipmentUnavailableAdjustmentColumnType.Extension] = (
        field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            },
        )
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
