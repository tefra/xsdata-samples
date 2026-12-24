from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airspace_type import AirspaceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Airspace(AirspaceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
