from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cache_hierarchy import CtCacheHierarchy

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCacheHierarchies:
    class Meta:
        name = "CT_CacheHierarchies"

    cache_hierarchy: list[CtCacheHierarchy] = field(
        default_factory=list,
        metadata={
            "name": "cacheHierarchy",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
