from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airspace_layer import AirspaceLayer

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceLayerPropertyType(AbstractAixmpropertyType):
    airspace_layer: AirspaceLayer | None = field(
        metadata={
            "name": "AirspaceLayer",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
