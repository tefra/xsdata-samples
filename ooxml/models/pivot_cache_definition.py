from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_pivot_cache_definition import CtPivotCacheDefinition

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class PivotCacheDefinition(CtPivotCacheDefinition):
    class Meta:
        name = "pivotCacheDefinition"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
