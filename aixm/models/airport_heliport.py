from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_heliport_type import AirportHeliportType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliport(AirportHeliportType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
