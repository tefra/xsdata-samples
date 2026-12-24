from __future__ import annotations

from dataclasses import dataclass

from aixm.models.meteorology_type import MeteorologyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Meteorology(MeteorologyType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
