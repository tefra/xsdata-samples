from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_approach_leg_type import AbstractApproachLegType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractApproachLeg(AbstractApproachLegType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
