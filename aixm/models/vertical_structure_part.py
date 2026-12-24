from __future__ import annotations

from dataclasses import dataclass

from aixm.models.vertical_structure_part_type import VerticalStructurePartType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VerticalStructurePart(VerticalStructurePartType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
