from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airspace_layer_class_type import AirspaceLayerClassType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceLayerClass(AirspaceLayerClassType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
