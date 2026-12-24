from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_heliport_collocation_type import (
    AirportHeliportCollocationType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportCollocation(AirportHeliportCollocationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
