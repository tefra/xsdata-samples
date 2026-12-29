from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cache_field import CtCacheField

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCacheFields:
    class Meta:
        name = "CT_CacheFields"

    cache_field: list[CtCacheField] = field(
        default_factory=list,
        metadata={
            "name": "cacheField",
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
