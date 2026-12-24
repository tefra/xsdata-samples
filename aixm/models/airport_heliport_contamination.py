from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_heliport_contamination_type import (
    AirportHeliportContaminationType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportContamination(AirportHeliportContaminationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
