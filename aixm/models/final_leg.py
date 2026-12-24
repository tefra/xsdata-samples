from __future__ import annotations

from dataclasses import dataclass

from aixm.models.final_leg_type import FinalLegType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FinalLeg(FinalLegType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
