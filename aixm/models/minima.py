from __future__ import annotations

from dataclasses import dataclass

from aixm.models.minima_type import MinimaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Minima(MinimaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
