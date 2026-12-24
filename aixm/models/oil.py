from __future__ import annotations

from dataclasses import dataclass

from aixm.models.oil_type import OilType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Oil(OilType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
