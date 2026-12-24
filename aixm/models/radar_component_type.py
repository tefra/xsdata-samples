from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.no_sequence_type import NoSequenceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.radar_equipment_property_type import (
    RadarEquipmentPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadarComponentType(AbstractAixmobjectType):
    collocation_group: NoSequenceType | None = field(
        default=None,
        metadata={
            "name": "collocationGroup",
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
    the_radar_equipment: RadarEquipmentPropertyType | None = field(
        default=None,
        metadata={
            "name": "theRadarEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
    extension: list[RadarComponentType.Extension] = field(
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
