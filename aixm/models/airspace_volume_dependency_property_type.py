from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airspace_volume_dependency import AirspaceVolumeDependency

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceVolumeDependencyPropertyType(AbstractAixmpropertyType):
    airspace_volume_dependency: AirspaceVolumeDependency | None = field(
        metadata={
            "name": "AirspaceVolumeDependency",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
