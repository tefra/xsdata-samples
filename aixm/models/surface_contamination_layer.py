from __future__ import annotations

from dataclasses import dataclass

from aixm.models.surface_contamination_layer_type import (
    SurfaceContaminationLayerType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurfaceContaminationLayer(SurfaceContaminationLayerType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
