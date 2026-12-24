from __future__ import annotations

from dataclasses import dataclass

from aixm.models.azimuth_type import AzimuthType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Azimuth(AzimuthType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
