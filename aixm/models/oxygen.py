from __future__ import annotations

from dataclasses import dataclass

from aixm.models.oxygen_type import OxygenType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Oxygen(OxygenType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
