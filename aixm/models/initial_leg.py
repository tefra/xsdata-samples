from __future__ import annotations

from dataclasses import dataclass

from aixm.models.initial_leg_type import InitialLegType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InitialLeg(InitialLegType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
