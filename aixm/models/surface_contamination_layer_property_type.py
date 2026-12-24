from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.surface_contamination_layer import SurfaceContaminationLayer

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurfaceContaminationLayerPropertyType(AbstractAixmpropertyType):
    surface_contamination_layer: SurfaceContaminationLayer | None = field(
        metadata={
            "name": "SurfaceContaminationLayer",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
