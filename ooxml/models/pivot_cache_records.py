from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_pivot_cache_records import CtPivotCacheRecords

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class PivotCacheRecords(CtPivotCacheRecords):
    class Meta:
        name = "pivotCacheRecords"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
