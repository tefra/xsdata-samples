from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airspace_layer_class import AirspaceLayerClass

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceLayerClassPropertyType(AbstractAixmpropertyType):
    airspace_layer_class: AirspaceLayerClass | None = field(
        metadata={
            "name": "AirspaceLayerClass",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
