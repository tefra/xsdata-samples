from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.surface_characteristics import SurfaceCharacteristics

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurfaceCharacteristicsPropertyType(AbstractAixmpropertyType):
    surface_characteristics: SurfaceCharacteristics | None = field(
        metadata={
            "name": "SurfaceCharacteristics",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
