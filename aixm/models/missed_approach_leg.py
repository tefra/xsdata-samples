from __future__ import annotations

from dataclasses import dataclass

from aixm.models.missed_approach_leg_type import MissedApproachLegType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MissedApproachLeg(MissedApproachLegType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
