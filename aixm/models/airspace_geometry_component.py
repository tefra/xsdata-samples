from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airspace_geometry_component_type import (
    AirspaceGeometryComponentType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceGeometryComponent(AirspaceGeometryComponentType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
