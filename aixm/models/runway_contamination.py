from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_contamination_type import RunwayContaminationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayContamination(RunwayContaminationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
