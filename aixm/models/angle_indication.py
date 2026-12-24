from __future__ import annotations

from dataclasses import dataclass

from aixm.models.angle_indication_type import AngleIndicationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AngleIndication(AngleIndicationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
