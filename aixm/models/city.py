from __future__ import annotations

from dataclasses import dataclass

from aixm.models.city_type import CityType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class City(CityType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
