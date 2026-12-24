from __future__ import annotations

from dataclasses import dataclass

from aixm.models.arc_type_1 import ArcType1

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CircleType(ArcType1):
    pass
