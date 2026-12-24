from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.vertical_structure_part import VerticalStructurePart

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VerticalStructurePartPropertyType(AbstractAixmpropertyType):
    vertical_structure_part: VerticalStructurePart | None = field(
        metadata={
            "name": "VerticalStructurePart",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
