from __future__ import annotations

from dataclasses import dataclass

from aixm.models.surface_characteristics_type import SurfaceCharacteristicsType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurfaceCharacteristics(SurfaceCharacteristicsType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
