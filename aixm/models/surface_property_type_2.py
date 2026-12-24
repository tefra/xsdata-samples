from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.elevated_surface import ElevatedSurface
from aixm.models.surface_2 import Surface2

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurfacePropertyType2(AbstractAixmpropertyType):
    class Meta:
        name = "SurfacePropertyType"

    elevated_surface_or_surface: ElevatedSurface | Surface2 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ElevatedSurface",
                    "type": ElevatedSurface,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Surface",
                    "type": Surface2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
            ),
        },
    )
