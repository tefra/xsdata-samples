from __future__ import annotations

from dataclasses import dataclass

from aixm.models.quantity_extent_type import QuantityExtentType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class QuantityExtent(QuantityExtentType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
