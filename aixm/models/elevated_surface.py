from __future__ import annotations

from dataclasses import dataclass

from aixm.models.elevated_surface_type import ElevatedSurfaceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ElevatedSurface(ElevatedSurfaceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
