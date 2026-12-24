from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_position_in_ilstype import CodePositionInIlstype
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.navaid_equipment_property_type import (
    NavaidEquipmentPropertyType,
)
from aixm.models.no_sequence_type import NoSequenceType
from aixm.models.note_property_type import NotePropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidComponentType(AbstractAixmobjectType):
    collocation_group: NoSequenceType | None = field(
        default=None,
        metadata={
            "name": "collocationGroup",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    marker_position: CodePositionInIlstype | None = field(
        default=None,
        metadata={
            "name": "markerPosition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    provides_navigable_location: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "providesNavigableLocation",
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
    extension: list[NavaidComponentType.Extension] = field(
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
