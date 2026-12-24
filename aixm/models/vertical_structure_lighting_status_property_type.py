from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.vertical_structure_lighting_status import (
    VerticalStructureLightingStatus,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VerticalStructureLightingStatusPropertyType(AbstractAixmpropertyType):
    vertical_structure_lighting_status: VerticalStructureLightingStatus = (
        field(
            metadata={
                "name": "VerticalStructureLightingStatus",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
