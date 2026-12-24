from __future__ import annotations

from dataclasses import dataclass

from aixm.models.vertical_structure_type import VerticalStructureType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VerticalStructure(VerticalStructureType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
