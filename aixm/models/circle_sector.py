from __future__ import annotations

from dataclasses import dataclass

from aixm.models.circle_sector_type import CircleSectorType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CircleSector(CircleSectorType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
