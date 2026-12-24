from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airspace_geometry_component import AirspaceGeometryComponent

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceGeometryComponentPropertyType(AbstractAixmpropertyType):
    airspace_geometry_component: AirspaceGeometryComponent | None = field(
        metadata={
            "name": "AirspaceGeometryComponent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
