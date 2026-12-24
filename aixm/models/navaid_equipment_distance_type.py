from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.navaid_equipment_property_type import (
    NavaidEquipmentPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_type import ValDistanceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidEquipmentDistanceType(AbstractAixmobjectType):
    distance: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    distance_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "distanceAccuracy",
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
    the_navaid_equipment: NavaidEquipmentPropertyType | None = field(
        default=None,
        metadata={
            "name": "theNavaidEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
    extension: list[NavaidEquipmentDistanceType.Extension] = field(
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
