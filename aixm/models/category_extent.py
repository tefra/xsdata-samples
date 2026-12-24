from __future__ import annotations

from dataclasses import dataclass

from aixm.models.category_extent_type import CategoryExtentType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CategoryExtent(CategoryExtentType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
