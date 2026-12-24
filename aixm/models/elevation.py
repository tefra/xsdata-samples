from __future__ import annotations

from dataclasses import dataclass

from aixm.models.elevation_type import ElevationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Elevation(ElevationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
