from __future__ import annotations

from dataclasses import dataclass

from aixm.models.angle_use_type import AngleUseType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AngleUse(AngleUseType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
