from __future__ import annotations

from dataclasses import dataclass

from aixm.models.cone_type import ConeType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Cone(ConeType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
