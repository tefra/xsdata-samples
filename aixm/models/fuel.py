from __future__ import annotations

from dataclasses import dataclass

from aixm.models.fuel_type import FuelType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Fuel(FuelType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
