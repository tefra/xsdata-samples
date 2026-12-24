from __future__ import annotations

from dataclasses import dataclass

from aixm.models.vertical_structure_lighting_status_type import (
    VerticalStructureLightingStatusType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VerticalStructureLightingStatus(VerticalStructureLightingStatusType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
