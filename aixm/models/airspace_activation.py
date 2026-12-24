from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airspace_activation_type import AirspaceActivationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceActivation(AirspaceActivationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
