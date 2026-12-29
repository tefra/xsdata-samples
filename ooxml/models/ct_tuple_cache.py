from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_pcdsdtcentries import CtPcdsdtcentries
from ooxml.models.ct_query_cache import CtQueryCache
from ooxml.models.ct_server_formats import CtServerFormats
from ooxml.models.ct_sets import CtSets

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTupleCache:
    class Meta:
        name = "CT_TupleCache"

    entries: CtPcdsdtcentries | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sets: CtSets | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    query_cache: CtQueryCache | None = field(
        default=None,
        metadata={
            "name": "queryCache",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    server_formats: CtServerFormats | None = field(
        default=None,
        metadata={
            "name": "serverFormats",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
