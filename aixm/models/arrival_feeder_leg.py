from __future__ import annotations

from dataclasses import dataclass

from aixm.models.arrival_feeder_leg_type import ArrivalFeederLegType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrivalFeederLeg(ArrivalFeederLegType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
