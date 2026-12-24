from __future__ import annotations

from dataclasses import dataclass

from aixm.models.arresting_gear_type import ArrestingGearType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrestingGear(ArrestingGearType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
