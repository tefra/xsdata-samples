from __future__ import annotations

from dataclasses import dataclass

from aixm.models.missed_approach_group_type import MissedApproachGroupType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MissedApproachGroup(MissedApproachGroupType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
