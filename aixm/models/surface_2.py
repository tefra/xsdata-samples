from __future__ import annotations

from dataclasses import dataclass

from aixm.models.surface_type_2 import SurfaceType2

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Surface2(SurfaceType2):
    class Meta:
        name = "Surface"
        namespace = "http://www.aixm.aero/schema/5.1.1"
